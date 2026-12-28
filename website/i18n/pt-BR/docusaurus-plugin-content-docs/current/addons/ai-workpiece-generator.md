# Gerador de Peças por IA

Crie designs para corte a laser a partir de descrições de texto usando inteligência artificial.

## Visão Geral

O addon Gerador de Peças por IA permite que você crie designs simplesmente descrevendo o que você
quer. Digite uma descrição como "uma forma de estrela simples" ou "uma engrenagem com 8 dentes" e a
IA gerará uma peça pronta para sua cortadora a laser.

O Gerador de Peças por IA é um addon integrado: ele já vem instalado com o Rayforge e não precisa
ser baixado. Normalmente ele fica ativado por padrão. Se estiver desativado ou ausente do menu
**Ferramentas**, ative-o nas configurações do aplicativo.

![Diálogo do Gerador de Peças por IA](/screenshots/addon-ai-workpiece-generator.webp)

## Ativar o addon

1. Abra as configurações do aplicativo e selecione **Addons**
2. Encontre **Gerador de Peças por IA** na lista de addons instalados
3. Ligue a chave na linha dele
4. Se o diálogo **Ativar dependências?** aparecer porque **Desenhista** está desativado, clique em
   **Ativar todos**

O comando **Gerar peça de trabalho com IA...** então aparece no menu **Ferramentas**.

## Requisitos

Antes de usar este addon, você precisa configurar um provedor de IA em **Provedores de IA** nas
configurações do aplicativo. Consulte [Provedor de IA](../application-settings/ai-provider.md) para
instruções de configuração.

## Usando o Gerador

1. Abra **Ferramentas → Gerar peça de trabalho com IA...**
2. Digite uma descrição da forma que você deseja criar
3. Especifique as dimensões em milímetros
4. Clique em **Gerar** para criar seu design
5. A peça gerada aparecerá em sua tela

## Dicas para Melhores Resultados

- **Seja específico**: "uma estrela de 5 pontas com pontas afiadas" funciona melhor que "uma
  estrela"
- **Mantenha simples**: A IA funciona melhor com designs geométricos diretos
- **Especifique detalhes**: Inclua detalhes importantes como número de dentes, cantos ou simetria
- **Use descrições físicas**: Descreva a forma, não os parâmetros de corte

## Exemplos de Prompts

- "uma forma de coração simples"
- "uma engrenagem com 12 dentes"
- "um hexágono com um buraco circular no centro"
- "uma seta apontando para a direita"
- "um floco de neve com 6 braços"

## Tópicos Relacionados

- [Provedor de IA](../application-settings/ai-provider.md) - Configurar provedores de IA
- [Desenhista](../features/sketcher/index.md) - Desenhar formas manualmente
