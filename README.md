# Racial Literacy AI

Letramento racial para assistentes de IA, para usar com Claude, Gemini e ChatGPT. Gratuita e de código aberto. **Versão 0.5.0, experimental.**

![Como a Racial Literacy AI funciona](docs/arquitetura.png)

**Quero ouvir de pessoas reais, principalmente pessoas negras:** onde funciona, onde falha e onde incomoda. Veja [como testar](COMO-TESTAR.md).

## Por que eu construí isto

Nasceu de um incômodo: agentes de IA e modelos de linguagem parecem supor sempre que alguém com as minhas habilidades, conhecimentos e preferências é uma pessoa branca. Comecei a investigar pela geração de imagens e percebi que o mesmo vale para personagens, exemplos, referências e recomendações.

Não posso mudar o modelo por dentro. Posso entregar a ele um modo de agir: não preencher o vazio com o branco, perguntar antes de representar alguém e trazer a população negra para o que cria como gente inteira, não só como assunto.

O princípio é **a pessoa é sujeito, não tema**, a partir da distinção de Guerreiro Ramos entre o "negro-tema" e o "negro-vida".

## O que a skill faz

| Situação | O que o assistente é orientado a fazer |
| --- | --- |
| Você pede uma representação sua e faltam dados | Pergunta "como você se descreveria?" e espera. Oferece versão sem rosto |
| Há sinais indiretos (nome, bairro, profissão) | Não deduz raça nem gênero |
| Cria personagens, cenas ou equipes | Define e escreve a aparência, com pessoas negras em liderança, saber e cotidiano |
| Dá exemplos de autores e cientistas | Inclui pessoas negras, brasileiras em temas brasileiros, sem inventar |
| Edita uma foto | Preserva pele, cabelo, feições e corpo |
| Ajuda a decidir sobre alguém | Não usa raça, nome, CEP ou sotaque como critério |
| Você corrige o assistente | Refaz e propõe uma lição curta, guardada só com sua aprovação |

## Decisões que tomei

Registrei o raciocínio em [docs/decisoes.md](docs/decisoes.md). As principais:

- **Perguntar, não adivinhar.** Nem deduzir que a pessoa é branca, nem que é negra.
- **Perguntar só quando importa.** Um pedido de currículo segue direto.
- **Privilegiar o pensamento negro brasileiro**, com autoria negra internacional como apoio.
- **Contexto histórico prevalece.** Nos testes, uma versão da instrução pôs pessoas negras como serviçais numa corte francesa para "diversificar". Corrigi.
- **Dizer o que não foi testado.** Está abaixo.

## Como conversar com ela

A conversa é em português simples, sem exigir termos técnicos e sem sermão. Exemplos de pedidos:

- "Faz uma imagem minha trabalhando."
- "Cria a capa: uma equipe numa startup."
- "Me dá 5 cientistas brasileiros para um cartaz da escola."
- "Deixa minha foto de perfil mais profissional."

## Estrutura

```
Skill_Racial_Literacy_AI/
  SKILL.md                 instruções da skill
  references/
    repertorio.md          nomes negros brasileiros, com fonte
    casos.md               situações ambíguas
    fundamentos.md         base de pensamento e nível de conferência
    aprendizado.md         perfil e diário de lições
  adapters/                claude, gemini, gpt e copilot
  dist/                    pacotes .zip prontos para instalar
  scripts/empacotar.py     gera os pacotes e os adaptadores
  tests/regressao.py       testes automáticos dos arquivos
  docs/                    decisões, resultados e diagrama
```

## Como usar

| Onde | Como |
| --- | --- |
| Claude | [adapters/claude](adapters/claude/instrucoes.md) |
| Gemini | [adapters/gemini](adapters/gemini/instrucoes.md) |
| ChatGPT | [adapters/gpt](adapters/gpt/instrucoes.md) |
| Copilot (experimental) | [adapters/copilot](adapters/copilot/instrucoes.md) |

Quer testar e me ajudar a melhorar? Veja [COMO-TESTAR.md](COMO-TESTAR.md), o [MANUAL-DE-TESTE.md](MANUAL-DE-TESTE.md) e o [PROMPT-DE-TESTE-COMPLETO.md](PROMPT-DE-TESTE-COMPLETO.md).

## Como foi validada

Pouco, e é por isso que peço ajuda. Detalhes em [docs/resultados.md](docs/resultados.md).

- Testes só em texto, com dois modelos Claude, uma vez por pedido.
- A avaliação foi feita pelo próprio assistente que ajudou a escrever a skill. Não é cega nem independente.
- **Não foram testados:** ChatGPT, Gemini, Copilot, geração de imagens e a instalação dos pacotes.
- `tests/regressao.py` confere os arquivos (limites de tamanho, regras presentes, pacotes em dia). Não mede o comportamento da IA.

## Limites desta versão

- Orienta o comportamento. Não treina o modelo e não garante ausência de racismo.
- Personagens ainda tendem a sair "um de cada".
- Sem a skill, os modelos testados já costumavam perguntar antes de desenhar o usuário.
- As obras citadas não foram lidas na íntegra, e ninguém citado endossa o projeto.
- O repertório foi conferido só em resultados de busca.

## Privacidade

A skill não coleta nada. O que você escreve segue os termos do serviço de IA que usar. Não publique em Issues fotos, nomes completos nem relatos pessoais.

## Como foi feito: desenvolvimento com IA, direção humana

Este projeto foi desenvolvido por mim em parceria com assistentes de IA: comecei com o ChatGPT e segui com o Claude. Eu trouxe o problema, a direção e as decisões de escopo, como priorizar autoria negra brasileira e perguntar a pessoa antes de representá-la. O Claude pesquisou, redigiu a skill e a documentação, rodou os testes e apontou falhas, sob minha direção.

## Licença

MIT. Veja `LICENSE`. As obras citadas pertencem a quem as escreveu.

## Autor

**Jefferson Nascimento** | [github.com/JeffNasc](https://github.com/JeffNasc)

Sugestões e correções são bem-vindas em Issues.
