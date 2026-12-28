# Addons

![Configurações de Addons](/screenshots/app-settings-addons.webp)

A página Addons mostra addons de extensão instalados e permite gerenciá-los.

## Visão Geral

Addons são extensões que adicionam funcionalidade ao Rayforge. Eles podem fornecer:

- Novas operações
- Filtros de importação/exportação
- Drivers de máquina
- Melhorias na interface
- Bibliotecas de materiais

## Serviços online

A opção **Ativar serviços externos de addons** controla o acesso ao registro online, a instalação
remota e os serviços de licença do Gumroad e Patreon. Quando desativada, os addons integrados e os
já instalados localmente continuam disponíveis, mas o Rayforge não faz solicitações a serviços
externos de addons.

## Addons Instalados

A lista de addons mostra todos os addons instalados com:

- **Nome**: O nome de exibição do addon
- **Versão**: Versão atual instalada
- **Descrição**: Breve descrição da funcionalidade
- **Status**: Se está ativado ou desativado
- **Chave de ativação**: Liga ou desliga o addon

## Addons integrados

O Rayforge vem com addons integrados já instalados. Eles aparecem na lista de addons instalados com
um ícone de addon integrado e não precisam ser baixados nem instalados. Addons integrados não podem
ser desinstalados, mas você pode ativá-los ou desativá-los com a chave na linha deles.

Alguns addons exigem outro addon. Se um addon necessário estiver desativado, ativar o addon abre um
diálogo **Ativar dependências?** que lista os addons ausentes; escolha **Ativar todos** para ativar
o addon junto com seus requisitos.

## Detalhes do Addon

![Visão de detalhes do addon](/screenshots/app-settings-addons-detail.webp)

Clique na linha de um addon — na lista de addons instalados ou no diálogo do Registro de Addons —
para abrir sua visão de detalhes. A visão de detalhes mostra:

- **Capturas de tela**: Uma galeria deslizável, quando o autor do addon fornece capturas
- **Descrição**: Uma descrição mais longa do que o addon faz, com formatação Markdown
- **Autor, versão e licença**
- Um link para o repositório do addon
- A ação **Instalar**, **Atualizar** ou **Desbloquear**, dependendo do estado do addon

As capturas de tela e a descrição longa são carregadas do registro online. Quando os serviços
externos de addons estão desativados ou o registro não pode ser alcançado, a visão de detalhes ainda
mostra as informações locais do addon.

## Gerenciando Addons

### Ativando e desativando addons

Cada linha de addon instalado tem uma chave à direita. Ligue-a para ativar o addon e desligue-a para
desativá-lo. As alterações entram em vigor imediatamente. Se o addon exigir dependências
desativadas, confirme o aviso **Ativar dependências?** com **Ativar todos**.

### Instalando Addons

Addons integrados já estão instalados; ignore esta seção para eles.

1. Abra a página **Addons** nas configurações do aplicativo
2. Clique em **Instalar novo addon...**
3. No diálogo **Registro de addons**, navegue pelos addons disponíveis. Clique na linha de um addon
   para abrir sua visão de detalhes ou clique em **Instalar** na linha
4. Confirme a instalação (addons da comunidade mostram um aviso de confiança)
5. Aguarde a conclusão da instalação; o addon aparece na lista de addons instalados

Para instalar um addon que não está no registro, clique em **Instalar de URL...**, digite a URL do
repositório Git no diálogo **Instalação manual** e clique em **Instalar**.

Instalar do registro ou de uma URL remota requer **Ativar serviços externos de addons**. Quando os
serviços externos estão desativados, addons integrados e instalados localmente continuam
disponíveis.

### Atualizando Addons

Quando atualizações estão disponíveis, um indicador aparece no diálogo do Registro de Addons. Clique
em **Atualizar** para instalar as atualizações disponíveis.

### Removendo Addons

1. Encontre o addon na lista de addons instalados
2. Clique no botão de desinstalação na linha dele
3. Confirme a remoção clicando em **Desinstalar**

Addons integrados não podem ser desinstalados; desative-os com a chave em vez disso.

<!-- prettier-ignore-start -->
:::warning
Remover um addon pode afetar documentos que usam seus recursos.
:::
<!-- prettier-ignore-end -->

## Addons da Comunidade

Addons que não foram criados pela equipe Rayforge são marcados como addons da comunidade com um
ícone dedicado nas listas de addons.

Ao instalar um addon da comunidade, um diálogo de confirmação explica que o addon não é fornecido
pelo próprio Rayforge e mostra um link para o repositório do addon. Abra o link no seu navegador
para revisar o código e o autor antes de continuar.

<!-- prettier-ignore-start -->
:::warning
Os addons têm o mesmo acesso ao seu computador e aos seus arquivos que o próprio Rayforge. Instale
addons da comunidade apenas se você confiar nos autores.
:::
<!-- prettier-ignore-end -->

## Fontes de Addons

Addons podem ser instalados de:

- **Repositórios**: Repositórios Git contendo addons
- **Registro oficial**: Addons selecionados pela equipe Rayforge

## Tópicos Relacionados

- [Gerador de Peças por IA](../addons/ai-workpiece-generator.md) - Gerar designs a partir de
  descrições de texto
- [Máquinas](machines) - Configuração de máquina
- [Materiais](materials) - Bibliotecas de materiais
- [Receitas](recipes) - Receitas de operação
