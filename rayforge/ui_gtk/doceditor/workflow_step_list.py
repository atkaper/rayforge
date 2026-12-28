"""A flat, editable list of a workflow's steps."""

from gettext import gettext as _
from typing import TYPE_CHECKING, cast

from gi.repository import Gtk

from ...core.step_registry import step_registry
from ...core.undo.list_cmd import ListItemCommand, ReorderListCommand
from ...core.workflow import Workflow
from ..shared.draglist import DragListBox
from ..shared.popover_menu import PopoverMenu
from .step_box import StepBox
from .step_settings.dialog import StepSettingsDialog

if TYPE_CHECKING:
    from ...doceditor.editor import DocEditor


def add_step_with_popover(
    editor: "DocEditor", workflow: Workflow, anchor: Gtk.Widget
) -> None:
    """Shows the step-type popup and adds the chosen step."""
    if workflow.doc is None:
        return
    root = anchor.get_root()
    window = root if isinstance(root, Gtk.Window) else None
    machine = editor.context.machine
    popup = PopoverMenu(
        step_factories=step_registry.get_factories(
            machine.get_capabilities() if machine else None
        ),
        context=editor.context,
    )
    popup.set_parent(anchor)
    popup.popup()

    def on_closed(popup: PopoverMenu) -> None:
        if workflow.doc is None or popup.selected_item is None:
            return
        new_step = popup.selected_item(editor.context)
        editor.step.apply_best_recipe_to_step(new_step)
        command = ListItemCommand(
            owner_obj=workflow,
            item=new_step,
            undo_command="remove_step",
            redo_command="add_step",
            name=_("Add step '{name}'").format(name=new_step.name),
        )
        workflow.doc.history_manager.execute(command)
        StepSettingsDialog.present_for_step(editor, new_step, window)

    popup.connect("closed", on_closed)


class WorkflowStepList(Gtk.Box):
    """Shows a workflow's steps as editable, reorderable rows."""

    def __init__(self, editor: "DocEditor", workflow: Workflow | None = None):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)
        self.editor = editor
        self.workflow: Workflow | None = None
        self.draglist = DragListBox()
        self.draglist.reordered.connect(self._on_reordered)
        self.append(self.draglist)
        self.set_workflow(workflow)

    def do_destroy(self):
        self._disconnect_workflow()

    def set_workflow(self, workflow: Workflow | None):
        """Shows a different workflow's steps."""
        if workflow is self.workflow:
            return
        self._disconnect_workflow()
        self.workflow = workflow
        if workflow is not None:
            workflow.updated.connect(self._on_workflow_changed)
            workflow.renamed.connect(self._on_workflow_changed)
            workflow.descendant_added.connect(self._on_workflow_changed)
            workflow.descendant_removed.connect(self._on_workflow_changed)
            workflow.descendant_updated.connect(self._on_workflow_changed)
        self._rebuild()

    def _disconnect_workflow(self):
        if self.workflow is None:
            return
        try:
            self.workflow.updated.disconnect(self._on_workflow_changed)
            self.workflow.renamed.disconnect(self._on_workflow_changed)
            self.workflow.descendant_added.disconnect(
                self._on_workflow_changed
            )
            self.workflow.descendant_removed.disconnect(
                self._on_workflow_changed
            )
            self.workflow.descendant_updated.disconnect(
                self._on_workflow_changed
            )
        except (TypeError, ValueError):
            pass
        self.workflow = None

    def _on_workflow_changed(self, sender, **kwargs):
        self._rebuild()

    def _rebuild(self):
        """Re-populates the rows from the workflow's current steps."""
        if self.workflow is None or not self.workflow.doc:
            self.draglist.remove_all()
            return

        current_steps = [row.data for row in self.draglist]  # type: ignore
        if current_steps == self.workflow.steps:
            for index, row in enumerate(self.draglist):
                row = cast(Gtk.ListBoxRow, row)
                stepbox = row.stepbox  # type: ignore
                stepbox.set_step_number(index + 1)
                stepbox.on_step_changed(stepbox.step)
            return

        self.draglist.remove_all()
        for number, step in enumerate(self.workflow, start=1):
            row = Gtk.ListBoxRow()
            row.data = step  # type: ignore
            stepbox = StepBox(self.editor, step, step_number=number)
            stepbox.delete_clicked.connect(self._on_delete_clicked)
            row.stepbox = stepbox  # type: ignore
            row.set_child(stepbox)
            self.draglist.add_row(row)

    def add_step(self, anchor: Gtk.Widget):
        """Shows the step-type popup anchored at *anchor*."""
        if self.workflow is None or not self.workflow.doc:
            return
        add_step_with_popover(self.editor, self.workflow, anchor)

    def _on_delete_clicked(self, sender, step, **kwargs):
        if self.workflow is None or not self.workflow.doc:
            return
        new_list = [item for item in self.workflow.steps if item is not step]
        command = ReorderListCommand(
            target_obj=self.workflow,
            list_property_name="steps",
            new_list=new_list,
            setter_method_name="set_steps",
            name=_("Remove step '{name}'").format(name=step.name),
        )
        self.workflow.doc.history_manager.execute(command)

    def _on_reordered(self, sender, **kwargs):
        if self.workflow is None or not self.workflow.doc:
            return
        new_order = [row.data for row in self.draglist]  # type: ignore
        command = ReorderListCommand(
            target_obj=self.workflow,
            list_property_name="steps",
            new_list=new_order,
            setter_method_name="set_steps",
            name=_("Reorder steps"),
        )
        self.workflow.doc.history_manager.execute(command)
