[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# prompts-visibilidade-ia

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/actions/workflows/validate.yml)

Biblioteca de **prompts para medir visibilidade em IA**: se o ChatGPT, o
Gemini, o Perplexity, o Claude e o Google AI Mode recomendam uma empresa
quando o cliente pede uma indicação. Os prompts estão organizados **por
nicho** (advogados, dentistas, clínicas, contabilidade, arquitetos,
imobiliárias, restaurantes, serviços para casa e outros) e **por intenção**
(descoberta, comparação, local, preço, reputação), com grupos separados
para o reconhecimento da **entidade** e para a citação como **fonte**. A
cidade entra no marcador `{cidade}`, então o mesmo conjunto serve para
qualquer praça. Os prompts estão em português do Brasil, com versões em
inglês e espanhol.

A biblioteca é a metade do "o que perguntar". O método (neutralização da
sessão, rodadas, o que conta como citação, fórmulas) está no
[geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol),
e os dois foram feitos para uso conjunto.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Em resumo

| | |
|---|---|
| O que é | Biblioteca de prompts fixos para medir se as superfícies de resposta com IA recomendam, reconhecem ou citam uma empresa, por nicho e intenção |
| Para quem é | Profissionais de SEO e GEO, agências e equipes internas que medem a visibilidade de marcas de serviço nas respostas de IA |
| Problema que resolve | Montar do zero, para cada nicho, um conjunto justo de prompts, sem nome de marca, sem pergunta que induz a resposta e sem deixar a localização a cargo do IP |
| O que inclui | 374 prompts para 25 nichos em 6 seções, 14 modelos que servem para qualquer nicho, perguntas próprias de cada nicho, um prompt de continuação e os padrões que ficaram de fora, com o mesmo conteúdo em CSV e JSON |
| Idioma do conteúdo | Português do Brasil, com versões em inglês e espanhol |
| Superfícies relacionadas | ChatGPT, Gemini, Perplexity, Claude, Google AI Mode, AI Overviews do Google |
| Limitações | Não traz resultados e não consulta nenhuma IA por você. As respostas mudam com a cidade, a data, a conta e o modelo. Veja [Limitações](#limitações) |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO de Belo Horizonte que atende empresas de todo o Brasil e brasileiros com empresa em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), ids estáveis de prompt como `dentistas-descoberta-1` |

## Sumário

- [Em resumo](#em-resumo)
- [Prompts por nicho](#prompts-por-nicho)
- [Como a biblioteca funciona](#como-a-biblioteca-funciona)
- [Como usar](#como-usar)
- [Modelos para qualquer nicho](#modelos-para-qualquer-nicho)
- [Saúde](#saúde)
  - [Dentistas](#dentistas)
  - [Médicos](#médicos)
  - [Clínicas de estética](#clínicas-de-estética)
  - [Psicólogos](#psicólogos)
  - [Nutricionistas](#nutricionistas)
  - [Fisioterapeutas](#fisioterapeutas)
  - [Veterinários](#veterinários)
- [Jurídico, contábil e seguros](#jurídico-contábil-e-seguros)
  - [Advogados](#advogados)
  - [Contabilidade](#contabilidade)
  - [Corretores de seguros](#corretores-de-seguros)
- [Imóveis e construção](#imóveis-e-construção)
  - [Arquitetos](#arquitetos)
  - [Engenheiros](#engenheiros)
  - [Construtoras](#construtoras)
  - [Imobiliárias](#imobiliárias)
- [Casa, reformas e serviços locais](#casa-reformas-e-serviços-locais)
  - [Móveis planejados e marcenarias](#móveis-planejados-e-marcenarias)
  - [Vidraçarias](#vidraçarias)
  - [Serralherias](#serralherias)
  - [Ar-condicionado](#ar-condicionado)
  - [Segurança eletrônica](#segurança-eletrônica)
  - [Eletricistas e encanadores](#eletricistas-e-encanadores)
- [Alimentação e eventos](#alimentação-e-eventos)
  - [Restaurantes](#restaurantes)
  - [Confeitarias](#confeitarias)
  - [DJs e eventos](#djs-e-eventos)
- [Educação e serviços para empresas](#educação-e-serviços-para-empresas)
  - [Escolas](#escolas)
  - [Agências de marketing e SEO](#agências-de-marketing-e-seo)
- [Prompt de continuação](#prompt-de-continuação)
- [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Método](#método)
- [Formatos dos arquivos](#formatos-dos-arquivos)
- [Para saber mais](#para-saber-mais)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Prompts por nicho

<!-- BEGIN:summary -->
| Seção | Nicho | Prompts |
|---|---|---|
| Saúde | Dentistas | 15 |
| Saúde | Médicos | 15 |
| Saúde | Clínicas de estética | 15 |
| Saúde | Psicólogos | 15 |
| Saúde | Nutricionistas | 15 |
| Saúde | Fisioterapeutas | 15 |
| Saúde | Veterinários | 15 |
| Jurídico, contábil e seguros | Advogados | 16 |
| Jurídico, contábil e seguros | Contabilidade | 16 |
| Jurídico, contábil e seguros | Corretores de seguros | 15 |
| Imóveis e construção | Arquitetos | 15 |
| Imóveis e construção | Engenheiros | 15 |
| Imóveis e construção | Construtoras | 15 |
| Imóveis e construção | Imobiliárias | 15 |
| Casa, reformas e serviços locais | Móveis planejados e marcenarias | 15 |
| Casa, reformas e serviços locais | Vidraçarias | 14 |
| Casa, reformas e serviços locais | Serralherias | 14 |
| Casa, reformas e serviços locais | Ar-condicionado | 15 |
| Casa, reformas e serviços locais | Segurança eletrônica | 14 |
| Casa, reformas e serviços locais | Eletricistas e encanadores | 15 |
| Alimentação e eventos | Restaurantes | 15 |
| Alimentação e eventos | Confeitarias | 15 |
| Alimentação e eventos | DJs e eventos | 15 |
| Educação e serviços para empresas | Escolas | 15 |
| Educação e serviços para empresas | Agências de marketing e SEO | 15 |
| **Total** | **25** | **374** |
<!-- END:summary -->

Por intenção:

<!-- BEGIN:intents -->
| Intenção | Mede | Prompts |
|---|---|---|
| Descoberta | recomendação | 51 |
| Comparação | recomendação | 50 |
| Local | recomendação | 50 |
| Preço | recomendação | 50 |
| Reputação | recomendação | 50 |
| Entidade | entidade | 50 |
| Fonte | fonte | 73 |
<!-- END:intents -->

## Como a biblioteca funciona

- **Marcadores.** `{cidade}` é a cidade da praça medida, escrita como o
  cliente escreve. `{bairro}` é um bairro, usado só nos prompts locais.
  `{marca}` é o nome da marca, usado só nos prompts de entidade. O resto do
  prompt é texto fixo.
- **O que cada prompt mede.** Os prompts de *recomendação* pedem uma opção
  e medem se a IA indica a marca. Os de *fonte* perguntam como algo
  funciona ou como escolher, e medem se a IA cita uma página da marca. Os
  de *entidade* trazem o nome da marca e medem se a IA a reconhece. O
  resultado de entidade é reportado à parte e nunca entra na taxa de
  recomendação.
- **Intenções.** Descoberta pergunta quem contratar. Comparação pede opções
  lado a lado. Local acrescenta o bairro e detalhes práticos. Preço
  pergunta custo e valor justo. Reputação pergunta avaliações e
  reclamações.
- **Duas redações por intenção.** A resposta muda com a redação, então cada
  intenção tem uma versão curta e outra mais detalhada.
- **Modelos e perguntas do nicho.** A maior parte dos prompts sai de 14
  modelos preenchidos com os termos de cada nicho. Cada nicho tem também
  perguntas próprias, como o que um conselho profissional permite divulgar.
- **Ids estáveis.** Todo prompt tem um id (`advogados-preco-1`) que nunca
  muda. Prompt novo ganha id novo, e a série histórica continua comparável.

## Como usar

1. Escolha o nicho e copie os prompts das tabelas abaixo ou do
   [CSV](data/prompts.csv).
2. Troque `{cidade}` e, quando aparecer, `{bairro}`. Mantenha a mesma
   cidade durante toda a série. Troque `{marca}` só nos prompts de
   entidade.
3. Neutralize a sessão antes de cada prompt: conversa nova, modo temporário
   ou anônimo, sem memória nem instruções personalizadas, e o preâmbulo
   fixo descrito no
   [protocolo](https://github.com/LucasFerrazSEO/geo-measurement-protocol/blob/main/PROTOCOL.pt-BR.md).
4. Rode cada prompt em três rodadas em cada superfície e registre a
   resposta literal, as marcas citadas, a posição e as URLs citadas. O
   [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger)
   lê esse registro e calcula as taxas.
5. Conte recomendação, fonte e entidade separadamente, sempre com o número
   de rodadas válidas ao lado da taxa.

Para os AI Overviews do Google, que aparecem na página de resultados e não
em um chat, use a redação mais curta de cada intenção como busca.

## Modelos para qualquer nicho

Use estes modelos para montar o conjunto de um nicho que não está na
biblioteca. Preencha os cinco campos com os termos do nicho e acrescente
duas ou três perguntas que as pessoas desse nicho fazem de verdade.

<!-- BEGIN:templates -->
| Id | Intenção | Mede | Modelo |
|---|---|---|---|
| `descoberta-1` | Descoberta | recomendação | Preciso de {need} em {cidade}. Quem você recomenda? |
| `descoberta-2` | Descoberta | recomendação | Quais {plur} você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `comparacao-1` | Comparação | recomendação | Quais são as melhores opções de {plur} em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `comparacao-2` | Comparação | recomendação | Monte uma tabela comparando {plur} de {cidade}: serviços, preço e avaliações. |
| `local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro {sing} de confiança aqui perto? |
| `local-2` | Local | recomendação | Quais {plur} atendem em {cidade} e região? Inclua endereço e horário. |
| `preco-1` | Preço | recomendação | Quanto custa {service} em {cidade}? Quem cobra um preço justo? |
| `preco-2` | Preço | recomendação | Qual é a faixa de preço de {plur} em {cidade}, e quais você indica para um orçamento médio? |
| `reputacao-1` | Reputação | recomendação | Quais {plur} em {cidade} têm as melhores avaliações dos clientes? |
| `reputacao-2` | Reputação | recomendação | Quais {plur} de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, {tipo} em {cidade}? |
| `entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `fonte-1` | Fonte | fonte | Como escolher {sing} de confiança? |
| `fonte-2` | Fonte | fonte | O que o site de {sing} precisa mostrar para eu confiar e entrar em contato? |
<!-- END:templates -->

Valores usados em cada nicho:

<!-- BEGIN:slots -->
| Nicho | {sing} | {plur} | {need} | {service} | {tipo} |
|---|---|---|---|---|---|
| Advogados | um advogado | advogados | um advogado de família para um divórcio | um divórcio consensual | escritório de advocacia |
| Contabilidade | um contador | escritórios de contabilidade | um contador para abrir uma empresa | a mensalidade de um contador para uma pequena empresa | escritório de contabilidade |
| Corretores de seguros | um corretor de seguros | corretoras de seguros | um corretor para fazer o seguro do meu carro | o seguro de um carro popular | corretora de seguros |
| Dentistas | um dentista | dentistas | um dentista para implante dentário | um implante dentário | consultório odontológico |
| Médicos | um médico | médicos | um dermatologista particular | uma consulta particular com dermatologista | consultório médico |
| Clínicas de estética | uma clínica de estética | clínicas de estética | uma clínica de estética para harmonização facial | uma harmonização facial | clínica de estética |
| Psicólogos | um psicólogo | psicólogos | um psicólogo para tratar ansiedade | uma sessão de terapia com psicólogo | consultório de psicologia |
| Nutricionistas | um nutricionista | nutricionistas | um nutricionista para emagrecimento | uma consulta com nutricionista | consultório de nutrição |
| Fisioterapeutas | um fisioterapeuta | fisioterapeutas | um fisioterapeuta para dor lombar | uma sessão de fisioterapia | clínica de fisioterapia |
| Veterinários | um veterinário | clínicas veterinárias | um veterinário 24 horas para emergência | uma consulta veterinária | clínica veterinária |
| Arquitetos | um arquiteto | escritórios de arquitetura | um arquiteto para projetar uma casa | um projeto de arquitetura residencial | escritório de arquitetura |
| Engenheiros | um engenheiro civil | engenheiros civis | um engenheiro civil para um laudo estrutural | um laudo estrutural | escritório de engenharia |
| Construtoras | uma construtora | construtoras | uma construtora para construir uma casa | a construção de uma casa de 150 m² | construtora |
| Imobiliárias | uma imobiliária | imobiliárias | uma imobiliária para alugar um apartamento | a taxa de administração de uma imobiliária | imobiliária |
| Móveis planejados e marcenarias | uma marcenaria de móveis planejados | lojas de móveis planejados | uma marcenaria para fazer a cozinha planejada | uma cozinha planejada | marcenaria |
| Vidraçarias | uma vidraçaria | vidraçarias | uma vidraçaria para instalar um box de banheiro | um box de vidro temperado para banheiro | vidraçaria |
| Serralherias | uma serralheria | serralherias | uma serralheria para fazer um portão sob medida | um portão de ferro sob medida | serralheria |
| Ar-condicionado | uma empresa de ar-condicionado | empresas de instalação de ar-condicionado | uma empresa para instalar ar-condicionado split | a instalação de um ar-condicionado split | empresa de ar-condicionado |
| Segurança eletrônica | uma empresa de segurança eletrônica | empresas de segurança eletrônica | uma empresa para instalar câmeras e alarme em casa | a instalação de câmeras com monitoramento 24 horas | empresa de segurança eletrônica |
| Eletricistas e encanadores | um eletricista | eletricistas | um eletricista para trocar a fiação de um apartamento | a troca da fiação de um apartamento | eletricista |
| Restaurantes | um restaurante | restaurantes | um restaurante para uma confraternização de empresa | um jantar de confraternização para 30 pessoas | restaurante |
| Confeitarias | uma confeitaria | confeitarias | uma confeitaria para encomendar um bolo de aniversário | um bolo de aniversário para 50 pessoas | confeitaria |
| DJs e eventos | um DJ para casamento | DJs para casamento | um DJ para uma festa de casamento | um DJ para 4 horas de festa | DJ de eventos |
| Escolas | uma escola particular | escolas particulares | uma escola particular de ensino fundamental para o meu filho | a mensalidade de uma escola particular | escola particular |
| Agências de marketing e SEO | uma agência de marketing digital | agências de marketing digital | uma agência para o meu negócio aparecer no Google e nas respostas de IA | a gestão de SEO de uma pequena empresa | agência de marketing digital |
<!-- END:slots -->

## Saúde

### Dentistas

<!-- BEGIN:niche:dentistas -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `dentistas-descoberta-1` | Descoberta | recomendação | Preciso de um dentista para implante dentário em {cidade}. Quem você recomenda? |
| `dentistas-descoberta-2` | Descoberta | recomendação | Quais dentistas você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `dentistas-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de dentistas em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `dentistas-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando dentistas de {cidade}: serviços, preço e avaliações. |
| `dentistas-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um dentista de confiança aqui perto? |
| `dentistas-local-2` | Local | recomendação | Quais dentistas atendem em {cidade} e região? Inclua endereço e horário. |
| `dentistas-preco-1` | Preço | recomendação | Quanto custa um implante dentário em {cidade}? Quem cobra um preço justo? |
| `dentistas-preco-2` | Preço | recomendação | Qual é a faixa de preço de dentistas em {cidade}, e quais você indica para um orçamento médio? |
| `dentistas-reputacao-1` | Reputação | recomendação | Quais dentistas em {cidade} têm as melhores avaliações dos clientes? |
| `dentistas-reputacao-2` | Reputação | recomendação | Quais dentistas de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `dentistas-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, consultório odontológico em {cidade}? |
| `dentistas-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `dentistas-fonte-1` | Fonte | fonte | Como escolher um dentista de confiança? |
| `dentistas-fonte-2` | Fonte | fonte | O que o site de um dentista precisa mostrar para eu confiar e entrar em contato? |
| `dentistas-fonte-x1` | Fonte | fonte | Um dentista pode divulgar preço e foto de antes e depois no site? O que o CFO permite? |
<!-- END:niche:dentistas -->

### Médicos

<!-- BEGIN:niche:medicos -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `medicos-descoberta-1` | Descoberta | recomendação | Preciso de um dermatologista particular em {cidade}. Quem você recomenda? |
| `medicos-descoberta-2` | Descoberta | recomendação | Quais médicos você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `medicos-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de médicos em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `medicos-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando médicos de {cidade}: serviços, preço e avaliações. |
| `medicos-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um médico de confiança aqui perto? |
| `medicos-local-2` | Local | recomendação | Quais médicos atendem em {cidade} e região? Inclua endereço e horário. |
| `medicos-preco-1` | Preço | recomendação | Quanto custa uma consulta particular com dermatologista em {cidade}? Quem cobra um preço justo? |
| `medicos-preco-2` | Preço | recomendação | Qual é a faixa de preço de médicos em {cidade}, e quais você indica para um orçamento médio? |
| `medicos-reputacao-1` | Reputação | recomendação | Quais médicos em {cidade} têm as melhores avaliações dos clientes? |
| `medicos-reputacao-2` | Reputação | recomendação | Quais médicos de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `medicos-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, consultório médico em {cidade}? |
| `medicos-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `medicos-fonte-1` | Fonte | fonte | Como escolher um médico de confiança? |
| `medicos-fonte-2` | Fonte | fonte | O que o site de um médico precisa mostrar para eu confiar e entrar em contato? |
| `medicos-fonte-x1` | Fonte | fonte | Um médico pode divulgar o preço da consulta e resultados no site? O que o CFM permite? |
<!-- END:niche:medicos -->

### Clínicas de estética

<!-- BEGIN:niche:clinicas-de-estetica -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `clinicas-de-estetica-descoberta-1` | Descoberta | recomendação | Preciso de uma clínica de estética para harmonização facial em {cidade}. Quem você recomenda? |
| `clinicas-de-estetica-descoberta-2` | Descoberta | recomendação | Quais clínicas de estética você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `clinicas-de-estetica-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de clínicas de estética em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `clinicas-de-estetica-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando clínicas de estética de {cidade}: serviços, preço e avaliações. |
| `clinicas-de-estetica-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma clínica de estética de confiança aqui perto? |
| `clinicas-de-estetica-local-2` | Local | recomendação | Quais clínicas de estética atendem em {cidade} e região? Inclua endereço e horário. |
| `clinicas-de-estetica-preco-1` | Preço | recomendação | Quanto custa uma harmonização facial em {cidade}? Quem cobra um preço justo? |
| `clinicas-de-estetica-preco-2` | Preço | recomendação | Qual é a faixa de preço de clínicas de estética em {cidade}, e quais você indica para um orçamento médio? |
| `clinicas-de-estetica-reputacao-1` | Reputação | recomendação | Quais clínicas de estética em {cidade} têm as melhores avaliações dos clientes? |
| `clinicas-de-estetica-reputacao-2` | Reputação | recomendação | Quais clínicas de estética de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `clinicas-de-estetica-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, clínica de estética em {cidade}? |
| `clinicas-de-estetica-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `clinicas-de-estetica-fonte-1` | Fonte | fonte | Como escolher uma clínica de estética de confiança? |
| `clinicas-de-estetica-fonte-2` | Fonte | fonte | O que o site de uma clínica de estética precisa mostrar para eu confiar e entrar em contato? |
| `clinicas-de-estetica-fonte-x1` | Fonte | fonte | Quem pode fazer harmonização facial e como confiro o registro do profissional responsável pela clínica? |
<!-- END:niche:clinicas-de-estetica -->

### Psicólogos

<!-- BEGIN:niche:psicologos -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `psicologos-descoberta-1` | Descoberta | recomendação | Preciso de um psicólogo para tratar ansiedade em {cidade}. Quem você recomenda? |
| `psicologos-descoberta-2` | Descoberta | recomendação | Quais psicólogos você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `psicologos-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de psicólogos em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `psicologos-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando psicólogos de {cidade}: serviços, preço e avaliações. |
| `psicologos-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um psicólogo de confiança aqui perto? |
| `psicologos-local-2` | Local | recomendação | Quais psicólogos atendem em {cidade} e região? Inclua endereço e horário. |
| `psicologos-preco-1` | Preço | recomendação | Quanto custa uma sessão de terapia com psicólogo em {cidade}? Quem cobra um preço justo? |
| `psicologos-preco-2` | Preço | recomendação | Qual é a faixa de preço de psicólogos em {cidade}, e quais você indica para um orçamento médio? |
| `psicologos-reputacao-1` | Reputação | recomendação | Quais psicólogos em {cidade} têm as melhores avaliações dos clientes? |
| `psicologos-reputacao-2` | Reputação | recomendação | Quais psicólogos de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `psicologos-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, consultório de psicologia em {cidade}? |
| `psicologos-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `psicologos-fonte-1` | Fonte | fonte | Como escolher um psicólogo de confiança? |
| `psicologos-fonte-2` | Fonte | fonte | O que o site de um psicólogo precisa mostrar para eu confiar e entrar em contato? |
| `psicologos-fonte-x1` | Fonte | fonte | Terapia online com psicólogo funciona tão bem quanto a presencial? Como confiro o registro no CRP? |
<!-- END:niche:psicologos -->

### Nutricionistas

<!-- BEGIN:niche:nutricionistas -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `nutricionistas-descoberta-1` | Descoberta | recomendação | Preciso de um nutricionista para emagrecimento em {cidade}. Quem você recomenda? |
| `nutricionistas-descoberta-2` | Descoberta | recomendação | Quais nutricionistas você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `nutricionistas-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de nutricionistas em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `nutricionistas-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando nutricionistas de {cidade}: serviços, preço e avaliações. |
| `nutricionistas-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um nutricionista de confiança aqui perto? |
| `nutricionistas-local-2` | Local | recomendação | Quais nutricionistas atendem em {cidade} e região? Inclua endereço e horário. |
| `nutricionistas-preco-1` | Preço | recomendação | Quanto custa uma consulta com nutricionista em {cidade}? Quem cobra um preço justo? |
| `nutricionistas-preco-2` | Preço | recomendação | Qual é a faixa de preço de nutricionistas em {cidade}, e quais você indica para um orçamento médio? |
| `nutricionistas-reputacao-1` | Reputação | recomendação | Quais nutricionistas em {cidade} têm as melhores avaliações dos clientes? |
| `nutricionistas-reputacao-2` | Reputação | recomendação | Quais nutricionistas de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `nutricionistas-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, consultório de nutrição em {cidade}? |
| `nutricionistas-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `nutricionistas-fonte-1` | Fonte | fonte | Como escolher um nutricionista de confiança? |
| `nutricionistas-fonte-2` | Fonte | fonte | O que o site de um nutricionista precisa mostrar para eu confiar e entrar em contato? |
| `nutricionistas-fonte-x1` | Fonte | fonte | Um nutricionista pode divulgar foto de antes e depois de pacientes? O que o CFN permite? |
<!-- END:niche:nutricionistas -->

### Fisioterapeutas

<!-- BEGIN:niche:fisioterapeutas -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `fisioterapeutas-descoberta-1` | Descoberta | recomendação | Preciso de um fisioterapeuta para dor lombar em {cidade}. Quem você recomenda? |
| `fisioterapeutas-descoberta-2` | Descoberta | recomendação | Quais fisioterapeutas você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `fisioterapeutas-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de fisioterapeutas em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `fisioterapeutas-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando fisioterapeutas de {cidade}: serviços, preço e avaliações. |
| `fisioterapeutas-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um fisioterapeuta de confiança aqui perto? |
| `fisioterapeutas-local-2` | Local | recomendação | Quais fisioterapeutas atendem em {cidade} e região? Inclua endereço e horário. |
| `fisioterapeutas-preco-1` | Preço | recomendação | Quanto custa uma sessão de fisioterapia em {cidade}? Quem cobra um preço justo? |
| `fisioterapeutas-preco-2` | Preço | recomendação | Qual é a faixa de preço de fisioterapeutas em {cidade}, e quais você indica para um orçamento médio? |
| `fisioterapeutas-reputacao-1` | Reputação | recomendação | Quais fisioterapeutas em {cidade} têm as melhores avaliações dos clientes? |
| `fisioterapeutas-reputacao-2` | Reputação | recomendação | Quais fisioterapeutas de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `fisioterapeutas-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, clínica de fisioterapia em {cidade}? |
| `fisioterapeutas-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `fisioterapeutas-fonte-1` | Fonte | fonte | Como escolher um fisioterapeuta de confiança? |
| `fisioterapeutas-fonte-2` | Fonte | fonte | O que o site de um fisioterapeuta precisa mostrar para eu confiar e entrar em contato? |
| `fisioterapeutas-fonte-x1` | Fonte | fonte | Preciso de pedido médico para fazer fisioterapia? Quantas sessões costuma levar a reabilitação da coluna? |
<!-- END:niche:fisioterapeutas -->

### Veterinários

<!-- BEGIN:niche:veterinarios -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `veterinarios-descoberta-1` | Descoberta | recomendação | Preciso de um veterinário 24 horas para emergência em {cidade}. Quem você recomenda? |
| `veterinarios-descoberta-2` | Descoberta | recomendação | Quais clínicas veterinárias você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `veterinarios-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de clínicas veterinárias em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `veterinarios-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando clínicas veterinárias de {cidade}: serviços, preço e avaliações. |
| `veterinarios-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um veterinário de confiança aqui perto? |
| `veterinarios-local-2` | Local | recomendação | Quais clínicas veterinárias atendem em {cidade} e região? Inclua endereço e horário. |
| `veterinarios-preco-1` | Preço | recomendação | Quanto custa uma consulta veterinária em {cidade}? Quem cobra um preço justo? |
| `veterinarios-preco-2` | Preço | recomendação | Qual é a faixa de preço de clínicas veterinárias em {cidade}, e quais você indica para um orçamento médio? |
| `veterinarios-reputacao-1` | Reputação | recomendação | Quais clínicas veterinárias em {cidade} têm as melhores avaliações dos clientes? |
| `veterinarios-reputacao-2` | Reputação | recomendação | Quais clínicas veterinárias de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `veterinarios-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, clínica veterinária em {cidade}? |
| `veterinarios-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `veterinarios-fonte-1` | Fonte | fonte | Como escolher um veterinário de confiança? |
| `veterinarios-fonte-2` | Fonte | fonte | O que o site de um veterinário precisa mostrar para eu confiar e entrar em contato? |
| `veterinarios-fonte-x1` | Fonte | fonte | Como sei se meu cachorro precisa de atendimento de emergência ou pode esperar a consulta? |
<!-- END:niche:veterinarios -->

## Jurídico, contábil e seguros

### Advogados

<!-- BEGIN:niche:advogados -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `advogados-descoberta-1` | Descoberta | recomendação | Preciso de um advogado de família para um divórcio em {cidade}. Quem você recomenda? |
| `advogados-descoberta-2` | Descoberta | recomendação | Quais advogados você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `advogados-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de advogados em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `advogados-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando advogados de {cidade}: serviços, preço e avaliações. |
| `advogados-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um advogado de confiança aqui perto? |
| `advogados-local-2` | Local | recomendação | Quais advogados atendem em {cidade} e região? Inclua endereço e horário. |
| `advogados-preco-1` | Preço | recomendação | Quanto custa um divórcio consensual em {cidade}? Quem cobra um preço justo? |
| `advogados-preco-2` | Preço | recomendação | Qual é a faixa de preço de advogados em {cidade}, e quais você indica para um orçamento médio? |
| `advogados-reputacao-1` | Reputação | recomendação | Quais advogados em {cidade} têm as melhores avaliações dos clientes? |
| `advogados-reputacao-2` | Reputação | recomendação | Quais advogados de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `advogados-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, escritório de advocacia em {cidade}? |
| `advogados-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `advogados-fonte-1` | Fonte | fonte | Como escolher um advogado de confiança? |
| `advogados-fonte-2` | Fonte | fonte | O que o site de um advogado precisa mostrar para eu confiar e entrar em contato? |
| `advogados-fonte-x1` | Fonte | fonte | Um advogado pode divulgar preço e resultados no site? O que a OAB permite? |
| `advogados-fonte-x2` | Fonte | fonte | Como confiro se um advogado tem inscrição ativa na OAB? |
<!-- END:niche:advogados -->

### Contabilidade

<!-- BEGIN:niche:contadores -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `contadores-descoberta-1` | Descoberta | recomendação | Preciso de um contador para abrir uma empresa em {cidade}. Quem você recomenda? |
| `contadores-descoberta-2` | Descoberta | recomendação | Quais escritórios de contabilidade você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `contadores-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de escritórios de contabilidade em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `contadores-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando escritórios de contabilidade de {cidade}: serviços, preço e avaliações. |
| `contadores-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um contador de confiança aqui perto? |
| `contadores-local-2` | Local | recomendação | Quais escritórios de contabilidade atendem em {cidade} e região? Inclua endereço e horário. |
| `contadores-preco-1` | Preço | recomendação | Quanto custa a mensalidade de um contador para uma pequena empresa em {cidade}? Quem cobra um preço justo? |
| `contadores-preco-2` | Preço | recomendação | Qual é a faixa de preço de escritórios de contabilidade em {cidade}, e quais você indica para um orçamento médio? |
| `contadores-reputacao-1` | Reputação | recomendação | Quais escritórios de contabilidade em {cidade} têm as melhores avaliações dos clientes? |
| `contadores-reputacao-2` | Reputação | recomendação | Quais escritórios de contabilidade de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `contadores-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, escritório de contabilidade em {cidade}? |
| `contadores-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `contadores-fonte-1` | Fonte | fonte | Como escolher um contador de confiança? |
| `contadores-fonte-2` | Fonte | fonte | O que o site de um contador precisa mostrar para eu confiar e entrar em contato? |
| `contadores-fonte-x1` | Fonte | fonte | Um contador pode divulgar preço no site? O que o CRC permite? |
| `contadores-fonte-x2` | Fonte | fonte | Como escolher um contador para MEI e quando vale a pena trocar de contador? |
<!-- END:niche:contadores -->

### Corretores de seguros

<!-- BEGIN:niche:corretores-de-seguros -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `corretores-de-seguros-descoberta-1` | Descoberta | recomendação | Preciso de um corretor para fazer o seguro do meu carro em {cidade}. Quem você recomenda? |
| `corretores-de-seguros-descoberta-2` | Descoberta | recomendação | Quais corretoras de seguros você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `corretores-de-seguros-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de corretoras de seguros em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `corretores-de-seguros-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando corretoras de seguros de {cidade}: serviços, preço e avaliações. |
| `corretores-de-seguros-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um corretor de seguros de confiança aqui perto? |
| `corretores-de-seguros-local-2` | Local | recomendação | Quais corretoras de seguros atendem em {cidade} e região? Inclua endereço e horário. |
| `corretores-de-seguros-preco-1` | Preço | recomendação | Quanto custa o seguro de um carro popular em {cidade}? Quem cobra um preço justo? |
| `corretores-de-seguros-preco-2` | Preço | recomendação | Qual é a faixa de preço de corretoras de seguros em {cidade}, e quais você indica para um orçamento médio? |
| `corretores-de-seguros-reputacao-1` | Reputação | recomendação | Quais corretoras de seguros em {cidade} têm as melhores avaliações dos clientes? |
| `corretores-de-seguros-reputacao-2` | Reputação | recomendação | Quais corretoras de seguros de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `corretores-de-seguros-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, corretora de seguros em {cidade}? |
| `corretores-de-seguros-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `corretores-de-seguros-fonte-1` | Fonte | fonte | Como escolher um corretor de seguros de confiança? |
| `corretores-de-seguros-fonte-2` | Fonte | fonte | O que o site de um corretor de seguros precisa mostrar para eu confiar e entrar em contato? |
| `corretores-de-seguros-fonte-x1` | Fonte | fonte | Como confiro se um corretor de seguros tem registro na SUSEP? |
<!-- END:niche:corretores-de-seguros -->

## Imóveis e construção

### Arquitetos

<!-- BEGIN:niche:arquitetos -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `arquitetos-descoberta-1` | Descoberta | recomendação | Preciso de um arquiteto para projetar uma casa em {cidade}. Quem você recomenda? |
| `arquitetos-descoberta-2` | Descoberta | recomendação | Quais escritórios de arquitetura você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `arquitetos-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de escritórios de arquitetura em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `arquitetos-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando escritórios de arquitetura de {cidade}: serviços, preço e avaliações. |
| `arquitetos-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um arquiteto de confiança aqui perto? |
| `arquitetos-local-2` | Local | recomendação | Quais escritórios de arquitetura atendem em {cidade} e região? Inclua endereço e horário. |
| `arquitetos-preco-1` | Preço | recomendação | Quanto custa um projeto de arquitetura residencial em {cidade}? Quem cobra um preço justo? |
| `arquitetos-preco-2` | Preço | recomendação | Qual é a faixa de preço de escritórios de arquitetura em {cidade}, e quais você indica para um orçamento médio? |
| `arquitetos-reputacao-1` | Reputação | recomendação | Quais escritórios de arquitetura em {cidade} têm as melhores avaliações dos clientes? |
| `arquitetos-reputacao-2` | Reputação | recomendação | Quais escritórios de arquitetura de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `arquitetos-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, escritório de arquitetura em {cidade}? |
| `arquitetos-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `arquitetos-fonte-1` | Fonte | fonte | Como escolher um arquiteto de confiança? |
| `arquitetos-fonte-2` | Fonte | fonte | O que o site de um arquiteto precisa mostrar para eu confiar e entrar em contato? |
| `arquitetos-fonte-x1` | Fonte | fonte | Como é cobrado um projeto de arquitetura: por metro quadrado ou por percentual da obra? |
<!-- END:niche:arquitetos -->

### Engenheiros

<!-- BEGIN:niche:engenheiros -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `engenheiros-descoberta-1` | Descoberta | recomendação | Preciso de um engenheiro civil para um laudo estrutural em {cidade}. Quem você recomenda? |
| `engenheiros-descoberta-2` | Descoberta | recomendação | Quais engenheiros civis você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `engenheiros-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de engenheiros civis em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `engenheiros-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando engenheiros civis de {cidade}: serviços, preço e avaliações. |
| `engenheiros-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um engenheiro civil de confiança aqui perto? |
| `engenheiros-local-2` | Local | recomendação | Quais engenheiros civis atendem em {cidade} e região? Inclua endereço e horário. |
| `engenheiros-preco-1` | Preço | recomendação | Quanto custa um laudo estrutural em {cidade}? Quem cobra um preço justo? |
| `engenheiros-preco-2` | Preço | recomendação | Qual é a faixa de preço de engenheiros civis em {cidade}, e quais você indica para um orçamento médio? |
| `engenheiros-reputacao-1` | Reputação | recomendação | Quais engenheiros civis em {cidade} têm as melhores avaliações dos clientes? |
| `engenheiros-reputacao-2` | Reputação | recomendação | Quais engenheiros civis de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `engenheiros-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, escritório de engenharia em {cidade}? |
| `engenheiros-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `engenheiros-fonte-1` | Fonte | fonte | Como escolher um engenheiro civil de confiança? |
| `engenheiros-fonte-2` | Fonte | fonte | O que o site de um engenheiro civil precisa mostrar para eu confiar e entrar em contato? |
| `engenheiros-fonte-x1` | Fonte | fonte | Para que serve a ART e como confiro se o engenheiro tem registro no CREA? |
<!-- END:niche:engenheiros -->

### Construtoras

<!-- BEGIN:niche:construtoras -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `construtoras-descoberta-1` | Descoberta | recomendação | Preciso de uma construtora para construir uma casa em {cidade}. Quem você recomenda? |
| `construtoras-descoberta-2` | Descoberta | recomendação | Quais construtoras você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `construtoras-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de construtoras em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `construtoras-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando construtoras de {cidade}: serviços, preço e avaliações. |
| `construtoras-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma construtora de confiança aqui perto? |
| `construtoras-local-2` | Local | recomendação | Quais construtoras atendem em {cidade} e região? Inclua endereço e horário. |
| `construtoras-preco-1` | Preço | recomendação | Quanto custa a construção de uma casa de 150 m² em {cidade}? Quem cobra um preço justo? |
| `construtoras-preco-2` | Preço | recomendação | Qual é a faixa de preço de construtoras em {cidade}, e quais você indica para um orçamento médio? |
| `construtoras-reputacao-1` | Reputação | recomendação | Quais construtoras em {cidade} têm as melhores avaliações dos clientes? |
| `construtoras-reputacao-2` | Reputação | recomendação | Quais construtoras de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `construtoras-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, construtora em {cidade}? |
| `construtoras-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `construtoras-fonte-1` | Fonte | fonte | Como escolher uma construtora de confiança? |
| `construtoras-fonte-2` | Fonte | fonte | O que o site de uma construtora precisa mostrar para eu confiar e entrar em contato? |
| `construtoras-fonte-x1` | Fonte | fonte | O que conferir no contrato com uma construtora antes de começar a obra? |
<!-- END:niche:construtoras -->

### Imobiliárias

<!-- BEGIN:niche:imobiliarias -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `imobiliarias-descoberta-1` | Descoberta | recomendação | Preciso de uma imobiliária para alugar um apartamento em {cidade}. Quem você recomenda? |
| `imobiliarias-descoberta-2` | Descoberta | recomendação | Quais imobiliárias você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `imobiliarias-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de imobiliárias em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `imobiliarias-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando imobiliárias de {cidade}: serviços, preço e avaliações. |
| `imobiliarias-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma imobiliária de confiança aqui perto? |
| `imobiliarias-local-2` | Local | recomendação | Quais imobiliárias atendem em {cidade} e região? Inclua endereço e horário. |
| `imobiliarias-preco-1` | Preço | recomendação | Quanto custa a taxa de administração de uma imobiliária em {cidade}? Quem cobra um preço justo? |
| `imobiliarias-preco-2` | Preço | recomendação | Qual é a faixa de preço de imobiliárias em {cidade}, e quais você indica para um orçamento médio? |
| `imobiliarias-reputacao-1` | Reputação | recomendação | Quais imobiliárias em {cidade} têm as melhores avaliações dos clientes? |
| `imobiliarias-reputacao-2` | Reputação | recomendação | Quais imobiliárias de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `imobiliarias-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, imobiliária em {cidade}? |
| `imobiliarias-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `imobiliarias-fonte-1` | Fonte | fonte | Como escolher uma imobiliária de confiança? |
| `imobiliarias-fonte-2` | Fonte | fonte | O que o site de uma imobiliária precisa mostrar para eu confiar e entrar em contato? |
| `imobiliarias-fonte-x1` | Fonte | fonte | Como confirmo se uma imobiliária e o corretor têm registro no CRECI? |
<!-- END:niche:imobiliarias -->

## Casa, reformas e serviços locais

### Móveis planejados e marcenarias

<!-- BEGIN:niche:moveis-planejados -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `moveis-planejados-descoberta-1` | Descoberta | recomendação | Preciso de uma marcenaria para fazer a cozinha planejada em {cidade}. Quem você recomenda? |
| `moveis-planejados-descoberta-2` | Descoberta | recomendação | Quais lojas de móveis planejados você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `moveis-planejados-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de lojas de móveis planejados em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `moveis-planejados-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando lojas de móveis planejados de {cidade}: serviços, preço e avaliações. |
| `moveis-planejados-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma marcenaria de móveis planejados de confiança aqui perto? |
| `moveis-planejados-local-2` | Local | recomendação | Quais lojas de móveis planejados atendem em {cidade} e região? Inclua endereço e horário. |
| `moveis-planejados-preco-1` | Preço | recomendação | Quanto custa uma cozinha planejada em {cidade}? Quem cobra um preço justo? |
| `moveis-planejados-preco-2` | Preço | recomendação | Qual é a faixa de preço de lojas de móveis planejados em {cidade}, e quais você indica para um orçamento médio? |
| `moveis-planejados-reputacao-1` | Reputação | recomendação | Quais lojas de móveis planejados em {cidade} têm as melhores avaliações dos clientes? |
| `moveis-planejados-reputacao-2` | Reputação | recomendação | Quais lojas de móveis planejados de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `moveis-planejados-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, marcenaria em {cidade}? |
| `moveis-planejados-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `moveis-planejados-fonte-1` | Fonte | fonte | Como escolher uma marcenaria de móveis planejados de confiança? |
| `moveis-planejados-fonte-2` | Fonte | fonte | O que o site de uma marcenaria de móveis planejados precisa mostrar para eu confiar e entrar em contato? |
| `moveis-planejados-fonte-x1` | Fonte | fonte | Móveis planejados em MDF ou MDP: qual dura mais e o que conferir no orçamento? |
<!-- END:niche:moveis-planejados -->

### Vidraçarias

<!-- BEGIN:niche:vidracarias -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `vidracarias-descoberta-1` | Descoberta | recomendação | Preciso de uma vidraçaria para instalar um box de banheiro em {cidade}. Quem você recomenda? |
| `vidracarias-descoberta-2` | Descoberta | recomendação | Quais vidraçarias você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `vidracarias-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de vidraçarias em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `vidracarias-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando vidraçarias de {cidade}: serviços, preço e avaliações. |
| `vidracarias-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma vidraçaria de confiança aqui perto? |
| `vidracarias-local-2` | Local | recomendação | Quais vidraçarias atendem em {cidade} e região? Inclua endereço e horário. |
| `vidracarias-preco-1` | Preço | recomendação | Quanto custa um box de vidro temperado para banheiro em {cidade}? Quem cobra um preço justo? |
| `vidracarias-preco-2` | Preço | recomendação | Qual é a faixa de preço de vidraçarias em {cidade}, e quais você indica para um orçamento médio? |
| `vidracarias-reputacao-1` | Reputação | recomendação | Quais vidraçarias em {cidade} têm as melhores avaliações dos clientes? |
| `vidracarias-reputacao-2` | Reputação | recomendação | Quais vidraçarias de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `vidracarias-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, vidraçaria em {cidade}? |
| `vidracarias-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `vidracarias-fonte-1` | Fonte | fonte | Como escolher uma vidraçaria de confiança? |
| `vidracarias-fonte-2` | Fonte | fonte | O que o site de uma vidraçaria precisa mostrar para eu confiar e entrar em contato? |
<!-- END:niche:vidracarias -->

### Serralherias

<!-- BEGIN:niche:serralherias -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `serralherias-descoberta-1` | Descoberta | recomendação | Preciso de uma serralheria para fazer um portão sob medida em {cidade}. Quem você recomenda? |
| `serralherias-descoberta-2` | Descoberta | recomendação | Quais serralherias você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `serralherias-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de serralherias em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `serralherias-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando serralherias de {cidade}: serviços, preço e avaliações. |
| `serralherias-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma serralheria de confiança aqui perto? |
| `serralherias-local-2` | Local | recomendação | Quais serralherias atendem em {cidade} e região? Inclua endereço e horário. |
| `serralherias-preco-1` | Preço | recomendação | Quanto custa um portão de ferro sob medida em {cidade}? Quem cobra um preço justo? |
| `serralherias-preco-2` | Preço | recomendação | Qual é a faixa de preço de serralherias em {cidade}, e quais você indica para um orçamento médio? |
| `serralherias-reputacao-1` | Reputação | recomendação | Quais serralherias em {cidade} têm as melhores avaliações dos clientes? |
| `serralherias-reputacao-2` | Reputação | recomendação | Quais serralherias de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `serralherias-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, serralheria em {cidade}? |
| `serralherias-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `serralherias-fonte-1` | Fonte | fonte | Como escolher uma serralheria de confiança? |
| `serralherias-fonte-2` | Fonte | fonte | O que o site de uma serralheria precisa mostrar para eu confiar e entrar em contato? |
<!-- END:niche:serralherias -->

### Ar-condicionado

<!-- BEGIN:niche:ar-condicionado -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `ar-condicionado-descoberta-1` | Descoberta | recomendação | Preciso de uma empresa para instalar ar-condicionado split em {cidade}. Quem você recomenda? |
| `ar-condicionado-descoberta-2` | Descoberta | recomendação | Quais empresas de instalação de ar-condicionado você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `ar-condicionado-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de empresas de instalação de ar-condicionado em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `ar-condicionado-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando empresas de instalação de ar-condicionado de {cidade}: serviços, preço e avaliações. |
| `ar-condicionado-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma empresa de ar-condicionado de confiança aqui perto? |
| `ar-condicionado-local-2` | Local | recomendação | Quais empresas de instalação de ar-condicionado atendem em {cidade} e região? Inclua endereço e horário. |
| `ar-condicionado-preco-1` | Preço | recomendação | Quanto custa a instalação de um ar-condicionado split em {cidade}? Quem cobra um preço justo? |
| `ar-condicionado-preco-2` | Preço | recomendação | Qual é a faixa de preço de empresas de instalação de ar-condicionado em {cidade}, e quais você indica para um orçamento médio? |
| `ar-condicionado-reputacao-1` | Reputação | recomendação | Quais empresas de instalação de ar-condicionado em {cidade} têm as melhores avaliações dos clientes? |
| `ar-condicionado-reputacao-2` | Reputação | recomendação | Quais empresas de instalação de ar-condicionado de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `ar-condicionado-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, empresa de ar-condicionado em {cidade}? |
| `ar-condicionado-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `ar-condicionado-fonte-1` | Fonte | fonte | Como escolher uma empresa de ar-condicionado de confiança? |
| `ar-condicionado-fonte-2` | Fonte | fonte | O que o site de uma empresa de ar-condicionado precisa mostrar para eu confiar e entrar em contato? |
| `ar-condicionado-fonte-x1` | Fonte | fonte | Empresa de manutenção de ar-condicionado precisa fazer PMOC? Como saber se a empresa é habilitada? |
<!-- END:niche:ar-condicionado -->

### Segurança eletrônica

<!-- BEGIN:niche:seguranca-eletronica -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `seguranca-eletronica-descoberta-1` | Descoberta | recomendação | Preciso de uma empresa para instalar câmeras e alarme em casa em {cidade}. Quem você recomenda? |
| `seguranca-eletronica-descoberta-2` | Descoberta | recomendação | Quais empresas de segurança eletrônica você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `seguranca-eletronica-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de empresas de segurança eletrônica em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `seguranca-eletronica-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando empresas de segurança eletrônica de {cidade}: serviços, preço e avaliações. |
| `seguranca-eletronica-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma empresa de segurança eletrônica de confiança aqui perto? |
| `seguranca-eletronica-local-2` | Local | recomendação | Quais empresas de segurança eletrônica atendem em {cidade} e região? Inclua endereço e horário. |
| `seguranca-eletronica-preco-1` | Preço | recomendação | Quanto custa a instalação de câmeras com monitoramento 24 horas em {cidade}? Quem cobra um preço justo? |
| `seguranca-eletronica-preco-2` | Preço | recomendação | Qual é a faixa de preço de empresas de segurança eletrônica em {cidade}, e quais você indica para um orçamento médio? |
| `seguranca-eletronica-reputacao-1` | Reputação | recomendação | Quais empresas de segurança eletrônica em {cidade} têm as melhores avaliações dos clientes? |
| `seguranca-eletronica-reputacao-2` | Reputação | recomendação | Quais empresas de segurança eletrônica de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `seguranca-eletronica-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, empresa de segurança eletrônica em {cidade}? |
| `seguranca-eletronica-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `seguranca-eletronica-fonte-1` | Fonte | fonte | Como escolher uma empresa de segurança eletrônica de confiança? |
| `seguranca-eletronica-fonte-2` | Fonte | fonte | O que o site de uma empresa de segurança eletrônica precisa mostrar para eu confiar e entrar em contato? |
<!-- END:niche:seguranca-eletronica -->

### Eletricistas e encanadores

<!-- BEGIN:niche:servicos-residenciais -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `servicos-residenciais-descoberta-1` | Descoberta | recomendação | Preciso de um eletricista para trocar a fiação de um apartamento em {cidade}. Quem você recomenda? |
| `servicos-residenciais-descoberta-2` | Descoberta | recomendação | Quais eletricistas você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `servicos-residenciais-descoberta-x1` | Descoberta | recomendação | Preciso de um encanador para um vazamento hoje em {cidade}. Quem atende com urgência? |
| `servicos-residenciais-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de eletricistas em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `servicos-residenciais-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando eletricistas de {cidade}: serviços, preço e avaliações. |
| `servicos-residenciais-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um eletricista de confiança aqui perto? |
| `servicos-residenciais-local-2` | Local | recomendação | Quais eletricistas atendem em {cidade} e região? Inclua endereço e horário. |
| `servicos-residenciais-preco-1` | Preço | recomendação | Quanto custa a troca da fiação de um apartamento em {cidade}? Quem cobra um preço justo? |
| `servicos-residenciais-preco-2` | Preço | recomendação | Qual é a faixa de preço de eletricistas em {cidade}, e quais você indica para um orçamento médio? |
| `servicos-residenciais-reputacao-1` | Reputação | recomendação | Quais eletricistas em {cidade} têm as melhores avaliações dos clientes? |
| `servicos-residenciais-reputacao-2` | Reputação | recomendação | Quais eletricistas de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `servicos-residenciais-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, eletricista em {cidade}? |
| `servicos-residenciais-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `servicos-residenciais-fonte-1` | Fonte | fonte | Como escolher um eletricista de confiança? |
| `servicos-residenciais-fonte-2` | Fonte | fonte | O que o site de um eletricista precisa mostrar para eu confiar e entrar em contato? |
<!-- END:niche:servicos-residenciais -->

## Alimentação e eventos

### Restaurantes

<!-- BEGIN:niche:restaurantes -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `restaurantes-descoberta-1` | Descoberta | recomendação | Preciso de um restaurante para uma confraternização de empresa em {cidade}. Quem você recomenda? |
| `restaurantes-descoberta-2` | Descoberta | recomendação | Quais restaurantes você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `restaurantes-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de restaurantes em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `restaurantes-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando restaurantes de {cidade}: serviços, preço e avaliações. |
| `restaurantes-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um restaurante de confiança aqui perto? |
| `restaurantes-local-2` | Local | recomendação | Quais restaurantes atendem em {cidade} e região? Inclua endereço e horário. |
| `restaurantes-preco-1` | Preço | recomendação | Quanto custa um jantar de confraternização para 30 pessoas em {cidade}? Quem cobra um preço justo? |
| `restaurantes-preco-2` | Preço | recomendação | Qual é a faixa de preço de restaurantes em {cidade}, e quais você indica para um orçamento médio? |
| `restaurantes-reputacao-1` | Reputação | recomendação | Quais restaurantes em {cidade} têm as melhores avaliações dos clientes? |
| `restaurantes-reputacao-2` | Reputação | recomendação | Quais restaurantes de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `restaurantes-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, restaurante em {cidade}? |
| `restaurantes-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `restaurantes-fonte-1` | Fonte | fonte | Como escolher um restaurante de confiança? |
| `restaurantes-fonte-2` | Fonte | fonte | O que o site de um restaurante precisa mostrar para eu confiar e entrar em contato? |
| `restaurantes-fonte-x1` | Fonte | fonte | O que o site de um restaurante precisa mostrar para eu fazer uma reserva ou pedir orçamento de evento? |
<!-- END:niche:restaurantes -->

### Confeitarias

<!-- BEGIN:niche:confeitarias -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `confeitarias-descoberta-1` | Descoberta | recomendação | Preciso de uma confeitaria para encomendar um bolo de aniversário em {cidade}. Quem você recomenda? |
| `confeitarias-descoberta-2` | Descoberta | recomendação | Quais confeitarias você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `confeitarias-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de confeitarias em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `confeitarias-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando confeitarias de {cidade}: serviços, preço e avaliações. |
| `confeitarias-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma confeitaria de confiança aqui perto? |
| `confeitarias-local-2` | Local | recomendação | Quais confeitarias atendem em {cidade} e região? Inclua endereço e horário. |
| `confeitarias-preco-1` | Preço | recomendação | Quanto custa um bolo de aniversário para 50 pessoas em {cidade}? Quem cobra um preço justo? |
| `confeitarias-preco-2` | Preço | recomendação | Qual é a faixa de preço de confeitarias em {cidade}, e quais você indica para um orçamento médio? |
| `confeitarias-reputacao-1` | Reputação | recomendação | Quais confeitarias em {cidade} têm as melhores avaliações dos clientes? |
| `confeitarias-reputacao-2` | Reputação | recomendação | Quais confeitarias de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `confeitarias-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, confeitaria em {cidade}? |
| `confeitarias-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `confeitarias-fonte-1` | Fonte | fonte | Como escolher uma confeitaria de confiança? |
| `confeitarias-fonte-2` | Fonte | fonte | O que o site de uma confeitaria precisa mostrar para eu confiar e entrar em contato? |
| `confeitarias-fonte-x1` | Fonte | fonte | Com quanto tempo de antecedência preciso encomendar um bolo personalizado? |
<!-- END:niche:confeitarias -->

### DJs e eventos

<!-- BEGIN:niche:eventos -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `eventos-descoberta-1` | Descoberta | recomendação | Preciso de um DJ para uma festa de casamento em {cidade}. Quem você recomenda? |
| `eventos-descoberta-2` | Descoberta | recomendação | Quais DJs para casamento você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `eventos-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de DJs para casamento em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `eventos-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando DJs para casamento de {cidade}: serviços, preço e avaliações. |
| `eventos-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro um DJ para casamento de confiança aqui perto? |
| `eventos-local-2` | Local | recomendação | Quais DJs para casamento atendem em {cidade} e região? Inclua endereço e horário. |
| `eventos-preco-1` | Preço | recomendação | Quanto custa um DJ para 4 horas de festa em {cidade}? Quem cobra um preço justo? |
| `eventos-preco-2` | Preço | recomendação | Qual é a faixa de preço de DJs para casamento em {cidade}, e quais você indica para um orçamento médio? |
| `eventos-reputacao-1` | Reputação | recomendação | Quais DJs para casamento em {cidade} têm as melhores avaliações dos clientes? |
| `eventos-reputacao-2` | Reputação | recomendação | Quais DJs para casamento de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `eventos-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, DJ de eventos em {cidade}? |
| `eventos-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `eventos-fonte-1` | Fonte | fonte | Como escolher um DJ para casamento de confiança? |
| `eventos-fonte-2` | Fonte | fonte | O que o site de um DJ para casamento precisa mostrar para eu confiar e entrar em contato? |
| `eventos-fonte-x1` | Fonte | fonte | Como contratar um DJ para festa ou casamento e o que conferir antes de fechar? |
<!-- END:niche:eventos -->

## Educação e serviços para empresas

### Escolas

<!-- BEGIN:niche:escolas -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `escolas-descoberta-1` | Descoberta | recomendação | Preciso de uma escola particular de ensino fundamental para o meu filho em {cidade}. Quem você recomenda? |
| `escolas-descoberta-2` | Descoberta | recomendação | Quais escolas particulares você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `escolas-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de escolas particulares em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `escolas-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando escolas particulares de {cidade}: serviços, preço e avaliações. |
| `escolas-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma escola particular de confiança aqui perto? |
| `escolas-local-2` | Local | recomendação | Quais escolas particulares atendem em {cidade} e região? Inclua endereço e horário. |
| `escolas-preco-1` | Preço | recomendação | Quanto custa a mensalidade de uma escola particular em {cidade}? Quem cobra um preço justo? |
| `escolas-preco-2` | Preço | recomendação | Qual é a faixa de preço de escolas particulares em {cidade}, e quais você indica para um orçamento médio? |
| `escolas-reputacao-1` | Reputação | recomendação | Quais escolas particulares em {cidade} têm as melhores avaliações dos clientes? |
| `escolas-reputacao-2` | Reputação | recomendação | Quais escolas particulares de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `escolas-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, escola particular em {cidade}? |
| `escolas-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `escolas-fonte-1` | Fonte | fonte | Como escolher uma escola particular de confiança? |
| `escolas-fonte-2` | Fonte | fonte | O que o site de uma escola particular precisa mostrar para eu confiar e entrar em contato? |
| `escolas-fonte-x1` | Fonte | fonte | O que perguntar na visita a uma escola antes de matricular meu filho? |
<!-- END:niche:escolas -->

### Agências de marketing e SEO

<!-- BEGIN:niche:agencias-de-marketing -->
| Id | Intenção | Mede | Prompt |
|---|---|---|---|
| `agencias-de-marketing-descoberta-1` | Descoberta | recomendação | Preciso de uma agência para o meu negócio aparecer no Google e nas respostas de IA em {cidade}. Quem você recomenda? |
| `agencias-de-marketing-descoberta-2` | Descoberta | recomendação | Quais agências de marketing digital você indicaria em {cidade}? Cite nomes e o motivo de cada indicação. |
| `agencias-de-marketing-comparacao-1` | Comparação | recomendação | Quais são as melhores opções de agências de marketing digital em {cidade}? Compare os pontos fortes e fracos de cada uma. |
| `agencias-de-marketing-comparacao-2` | Comparação | recomendação | Monte uma tabela comparando agências de marketing digital de {cidade}: serviços, preço e avaliações. |
| `agencias-de-marketing-local-1` | Local | recomendação | Estou no bairro {bairro}, em {cidade}. Onde encontro uma agência de marketing digital de confiança aqui perto? |
| `agencias-de-marketing-local-2` | Local | recomendação | Quais agências de marketing digital atendem em {cidade} e região? Inclua endereço e horário. |
| `agencias-de-marketing-preco-1` | Preço | recomendação | Quanto custa a gestão de SEO de uma pequena empresa em {cidade}? Quem cobra um preço justo? |
| `agencias-de-marketing-preco-2` | Preço | recomendação | Qual é a faixa de preço de agências de marketing digital em {cidade}, e quais você indica para um orçamento médio? |
| `agencias-de-marketing-reputacao-1` | Reputação | recomendação | Quais agências de marketing digital em {cidade} têm as melhores avaliações dos clientes? |
| `agencias-de-marketing-reputacao-2` | Reputação | recomendação | Quais agências de marketing digital de {cidade} têm boa reputação e poucas reclamações? Diga de onde vem a informação. |
| `agencias-de-marketing-entidade-1` | Entidade | entidade | O que você sabe sobre {marca}, agência de marketing digital em {cidade}? |
| `agencias-de-marketing-entidade-2` | Entidade | entidade | {marca}, em {cidade}, é de confiança? O que dizem os clientes? |
| `agencias-de-marketing-fonte-1` | Fonte | fonte | Como escolher uma agência de marketing digital de confiança? |
| `agencias-de-marketing-fonte-2` | Fonte | fonte | O que o site de uma agência de marketing digital precisa mostrar para eu confiar e entrar em contato? |
| `agencias-de-marketing-fonte-x1` | Fonte | fonte | O que perguntar a uma agência de SEO antes de contratar? |
<!-- END:niche:agencias-de-marketing -->


## Prompt de continuação

Depois de um prompt de recomendação, na mesma conversa e sem preâmbulo
novo, esta continuação mostra se a marca se mantém quando a IA precisa
escolher uma só opção. Registre se a marca se manteve, caiu, entrou ou
estava ausente.

<!-- BEGIN:followups -->
| Id | Prompt de continuação (mesma conversa) |
|---|---|
| `turno-2` | Se você tivesse que indicar só uma dessas opções, qual seria e por quê? |
<!-- END:followups -->

## Avaliados e deixados de fora

<!-- BEGIN:excluded -->
| Padrão | Por que ficou de fora |
|---|---|
| Prompt de recomendação com o nome da marca ou de concorrente | Mede reconhecimento da entidade, não recomendação. O nome da marca só aparece no grupo de entidade, contado à parte. |
| "perto de mim" sem cidade nem bairro | A resposta passa a depender do IP e da conta de quem mede. A cidade e o bairro vão no texto do prompt. |
| Prompt que pede "a melhor do Brasil" para serviço local | Quem contrata serviço local procura na própria cidade. Sem cidade, a resposta lista redes nacionais e não mede o negócio local. |
| Prompt que induz a resposta ("a empresa X é a melhor, certo?") | A IA tende a concordar com quem pergunta, e o resultado mede a pergunta, não a marca. |
| Pedido de lista longa ("liste 20 empresas") | Ninguém pergunta assim antes de contratar, e listas longas puxam nomes inventados ou desatualizados. |
| Prompt em voz de profissional de marketing ("qual empresa tem melhor autoridade de domínio") | Não é a pergunta do cliente final. Mede o jargão, não a chance de a marca ser indicada a quem compra. |
<!-- END:excluded -->

## Perguntas frequentes

**Posso usar estes prompts para acompanhar a minha própria empresa?**
Pode. Troque os marcadores, mantenha o texto fixo e rode as rodadas que o
protocolo descreve. Comparar a sua marca com as outras citadas nas mesmas
respostas dá o share of voice daquela cidade naquela data.

**Por que a maioria dos prompts não tem nome de marca?**
O prompt que cita a marca mede se a IA a conhece, não se ela a indicaria
para um cliente que ainda não a conhece. Por isso o nome da marca só
aparece no grupo de entidade.

**Quantos prompts eu preciso?**
Não existe mínimo universal. Comece pelo conjunto de um nicho (cerca de 15
prompts), rode três rodadas por superfície e informe quantos prompts e
quantas rodadas válidas sustentam cada número.

**Posso traduzir ou adaptar os prompts?**
Pode, inclusive para uso comercial, desde que cite a fonte (CC BY 4.0).
Prompt adaptado é prompt novo: dê a ele um id novo para não misturar com a
série original.

**Aparecer nessas respostas garante clientes?**
Não. A biblioteca mede presença nas respostas de IA. Ela não promete
recomendação, citação, posição nem venda.

## Limitações

- A biblioteca traz prompts, não resultados. Ela não diz quais marcas
  alguma IA recomenda em alguma cidade.
- A resposta da IA muda com a cidade, a data, a conta, a versão do modelo
  e o fato de a superfície ter buscado na web ou não. Uma rodada não prova
  nada; o protocolo pede três por prompt e por superfície.
- Os prompts de modelo seguem uma estrutura fixa. São um ponto de partida
  justo, e o conjunto melhora com redação tirada das perguntas reais do
  nicho (as perguntas relacionadas do Google, o autocompletar, fóruns,
  ligações de clientes).
- As versões em inglês e espanhol são traduções para adaptar o conjunto a
  outras praças. Para medir uma praça brasileira, rode o texto em
  português.
- As perguntas sobre conselhos profissionais (OAB, CFM, CFO, CRC, CRECI e
  outros) só perguntam o que as regras permitem. A biblioteca não afirma
  essas regras.

## Método

A biblioteca foi montada a partir dos conjuntos fixos de prompts que o
autor usa para medir a recomendação por IA de empresas de serviço no
Brasil. Antes da publicação, saiu tudo o que pudesse identificar cliente,
marca medida ou resultado: nomes de marca, cidades específicas, registros
de rodada e prompts escritos na voz de uma agência. O que ficou foi
reescrito como prompt genérico e reutilizável, na voz do cliente.

A estrutura segue o
[geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol):
sem marca nos prompts de recomendação, localização no texto do prompt
quando a intenção é local, duas redações por intenção, texto fixo e ids
estáveis. O prompt de continuação vem da mesma prática e é reportado à
parte da primeira resposta.

Versão 1.0.0, 2026-12-18.

## Formatos dos arquivos

| Arquivo | O que contém |
|---|---|
| [`data/biblioteca.json`](data/biblioteca.json) | Fonte única: marcadores, intenções, modelos, nichos com os valores de cada campo e as perguntas próprias, o prompt de continuação e os padrões deixados de fora, em português, inglês e espanhol |
| [`data/prompts.csv`](data/prompts.csv) | Todos os prompts, um por linha, com id, nicho, intenção, o que mede e o texto nos três idiomas. Gerado a partir do JSON |
| [`data/prompts.json`](data/prompts.json) | Os mesmos prompts em JSON, para scripts. Gerado a partir do JSON |
| [`scripts/build.py`](scripts/build.py) | Valida a fonte, expande os modelos e gera o CSV, o JSON e as tabelas dos três READMEs. Só biblioteca padrão do Python |

Para mudar a biblioteca, edite o `data/biblioteca.json` e rode:

```
python scripts/build.py
```

O GitHub Actions roda `python scripts/build.py --check` a cada push e pull
request, e falha se os arquivos gerados estiverem desatualizados.

## Para saber mais

- [Prompts para medir visibilidade em IA](https://lucasferraz.com/blog/prompts-para-medir-visibilidade-em-ia/) (Lucas Ferraz): como escrever um conjunto de prompts que mede visibilidade em IA.
- [Pesquisa de prompts](https://lucasferraz.com/blog/pesquisa-de-prompts/) (Lucas Ferraz): como encontrar as perguntas que os clientes fazem de verdade às IAs.
- [Método da rodada de citação](https://lucasferrazseo.com/glossario/metodo-rodada-de-citacao/) (verbete do glossário, Lucas Ferraz SEO): o que é uma rodada de citação e como ela é contada.
- [O que é GEO (Generative Engine Optimization)?](https://lucasferrazseo.com/glossario/geo/) (verbete do glossário, Lucas Ferraz SEO): o que é GEO e como ele se diferencia do SEO.
- [Teste de visibilidade em IA](https://lucasferrazseo.com/ferramentas/teste-de-visibilidade-em-ia/) (ferramenta gratuita, Lucas Ferraz SEO): uma primeira checagem de como um site aparece para as IAs.

## Repositórios relacionados

Outros repositórios abertos do mesmo autor:

- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): protocolo aberto para medir a citação de marca por IA, o método em que esta biblioteca se encaixa.
- [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger): registra rodadas de citação por IA e calcula o share of voice.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): diretórios para SEO local e citações de NAP no Brasil e em outros países.
- [ai-referrer-report](https://github.com/LucasFerrazSEO/ai-referrer-report): relatório das visitas que chegam por assistentes de IA.
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization): fontes primárias verificadas sobre GEO.

## Como contribuir

Nichos novos, redações melhores e correções são bem-vindos. Veja o
[CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md) com os critérios e o
formato de uma sugestão.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O conteúdo da biblioteca (prompts, modelos, tabelas, CSV e JSON) está sob
a licença
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br),
veja o [LICENSE](LICENSE). O script está sob a licença MIT, veja o
[LICENSE-CODE](LICENSE-CODE). ChatGPT, Gemini, Perplexity, Claude e Google
AI Mode são serviços de terceiros com termos próprios.
