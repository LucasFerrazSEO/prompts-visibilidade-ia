[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a melhorar esta biblioteca. Nichos novos, redações
melhores, correções de tradução e novos padrões a deixar de fora são
bem-vindos pelas [Issues do GitHub](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/issues)
ou por pull request.

## O que um prompt precisa seguir

1. **Voz do cliente.** É escrito como pergunta quem compra o serviço, não
   no jargão de marketing.
2. **Sem marca nos prompts de recomendação e de fonte.** Nome de marca só
   entra no grupo de entidade, pelo marcador `{marca}`.
3. **Localização no texto.** Quando a intenção é local, a cidade vai em
   `{cidade}` e, se precisar, o bairro em `{bairro}`. Nada de "perto de
   mim" sem lugar.
4. **Sem induzir.** Não sugere a resposta nem pede que a IA concorde.
5. **Sem promessa.** Não afirma resultado, regra ou fato como verdade. A
   pergunta sobre o que um conselho profissional permite pergunta, não
   responde.

## Como sugerir um nicho

Abra uma issue ou um pull request com:

- o nome do nicho em português, inglês e espanhol;
- os cinco valores dos campos (`sing`, `plur`, `need`, `service`, `tipo`)
  nos três idiomas, conferidos lendo os modelos já preenchidos;
- de uma a três perguntas que as pessoas desse nicho fazem de verdade, e
  de onde veio a redação (perguntas relacionadas do Google, autocompletar,
  fórum, ligações de clientes).

## Pull request

1. Edite só o `data/biblioteca.json`. O CSV, o JSON gerado e as tabelas
   dos READMEs são gerados.
2. Os ids dos prompts saem do id do nicho e não mudam. Redação nova é
   prompt novo, nunca edição de um prompt existente.
3. Não use o caractere `|` em nenhum texto.
4. Rode `python scripts/build.py` e inclua no commit os arquivos
   alterados.

## Correções

Correções de tradução e de gramática nas versões em inglês e espanhol são
versões de correção. Mudar o texto em português de um prompt existente
quebra a série, então vira prompt novo com id novo.
