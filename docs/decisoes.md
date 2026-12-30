# Decisões do projeto

Autor: Jefferson Nascimento, com assistentes de IA no desenvolvimento. Este documento registra o caminho do problema à versão publicada e o motivo de cada escolha.

## 1. O problema
Assistentes de IA tendem a supor que uma pessoa competente, sem descrição, é branca. O incômodo começou na imagem e se estende a texto, exemplos e decisões.

## 2. O primeiro ciclo
Comecei com o ChatGPT. As versões até a 0.3.0 reuniram base de estudo, casos de teste e uma primeira skill. O piloto em texto quase não mostrou diferença entre usar e não usar a skill, e imagens não foram testadas.

## 3. Perguntar antes de representar
Quando o resultado depende da aparência e faltam dados, o assistente pergunta como a pessoa se descreveria e espera. A pergunta é aberta, sem lista de raças. Também não pode presumir que a pessoa é negra.

## 4. Sujeito, não tema
Pessoas negras entram como protagonistas, especialistas, famílias e gente comum, sem anunciar e sem esperar o assunto ser racismo.

## 5. Autoria negra brasileira em primeiro lugar
Categorias brasileiras antes das importadas, com autoria negra internacional como apoio. As fontes têm o nível de conferência marcado em `references/fundamentos.md`.

## 6. Os testes que mudaram a skill
- Na lista de matemáticos, o brasileiro negro aparecia só como item extra. A regra passou a pedir presença na lista principal.
- Uma versão curta pôs pessoas negras como serviçais numa corte francesa e afirmou que havia registro. Passei a proibir esse acréscimo e a afirmação sem confirmação.
- Os personagens saíam um de cada grupo. Acrescentei a regra, que **ainda não resolveu**.

## 7. Aprendizado sem prometer treino
Uma skill não altera os pesos do modelo. As correções viram lições aprovadas pelo usuário, que podem um dia virar dados de ajuste.

## 8. Formatos por plataforma
Skill em .zip para Claude e Gemini. Instruções para colar no ChatGPT, em duas medidas (5.000 e 1.500 caracteres), e no Copilot.

## O que ainda falta
- Testes com pessoas reais, principalmente pessoas negras.
- Testes com imagens e em ChatGPT, Gemini e Copilot.
- Avaliação independente e cega.
- Resolver o "um de cada".
- Revisão do repertório e das fontes no original.
