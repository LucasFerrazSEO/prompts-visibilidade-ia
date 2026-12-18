**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# prompts-visibilidade-ia

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/actions/workflows/validate.yml)

A library of **prompts to measure AI visibility**: whether ChatGPT, Gemini,
Perplexity, Claude and Google AI Mode recommend a business when a customer
asks for one. The prompts are organized **by niche** (lawyers, dentists,
clinics, accountants, architects, real estate agencies, restaurants, home
services and more) and **by intent** (discovery, comparison, local, price,
reputation), with separate groups for **entity** recognition and **source**
citation. The city goes in the `{cidade}` marker, so the same set works in
any market. Prompts are written in Brazilian Portuguese, with English and
Spanish versions.

The library is the "what to ask" half. The method (session
neutralization, rounds, what counts as a citation, formulas) is in the
[geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol),
and the two are meant to be used together.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

## At a glance

| | |
|---|---|
| What it is | Library of fixed prompts to measure whether AI answer surfaces recommend, recognize or cite a business, by niche and intent |
| Who it is for | SEO and GEO professionals, agencies and in-house teams who measure brand visibility in AI answers for service businesses |
| Problem it solves | Writing a fair prompt set from scratch for each niche, without brand names, leading questions or location left to the IP address |
| What it includes | 374 prompts for 25 niches in 6 sections, 14 templates that work for any niche, niche-specific questions, a follow-up prompt and the patterns left out, with the same content in CSV and JSON |
| Content language | Brazilian Portuguese, with English and Spanish versions |
| Related surfaces | ChatGPT, Gemini, Perplexity, Claude, Google AI Mode, Google AI Overviews |
| Limitations | It holds no results and does not query any AI for you. Answers change by city, date, account and model. See [Limitations](#limitations) |
| License | Content CC BY 4.0, code MIT |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`), stable prompt ids such as `dentistas-descoberta-1` |

## Contents

- [At a glance](#at-a-glance)
- [Prompts by niche](#prompts-by-niche)
- [How the library works](#how-the-library-works)
- [How to use it](#how-to-use-it)
- [Templates for any niche](#templates-for-any-niche)
- [Health](#health)
  - [Dentists](#dentists)
  - [Doctors](#doctors)
  - [Aesthetic clinics](#aesthetic-clinics)
  - [Psychologists](#psychologists)
  - [Dietitians](#dietitians)
  - [Physiotherapists](#physiotherapists)
  - [Vets](#vets)
- [Law, accounting and insurance](#law-accounting-and-insurance)
  - [Lawyers](#lawyers)
  - [Accountants](#accountants)
  - [Insurance brokers](#insurance-brokers)
- [Real estate and construction](#real-estate-and-construction)
  - [Architects](#architects)
  - [Engineers](#engineers)
  - [Construction companies](#construction-companies)
  - [Real estate agencies](#real-estate-agencies)
- [Home, renovation and local services](#home-renovation-and-local-services)
  - [Custom furniture](#custom-furniture)
  - [Glass companies](#glass-companies)
  - [Metalwork shops](#metalwork-shops)
  - [Air conditioning](#air-conditioning)
  - [Security systems](#security-systems)
  - [Electricians and plumbers](#electricians-and-plumbers)
- [Food and events](#food-and-events)
  - [Restaurants](#restaurants)
  - [Cake shops](#cake-shops)
  - [DJs and events](#djs-and-events)
- [Education and business services](#education-and-business-services)
  - [Schools](#schools)
  - [Marketing and SEO agencies](#marketing-and-seo-agencies)
- [Follow-up prompt](#follow-up-prompt)
- [Evaluated and left out](#evaluated-and-left-out)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Method](#method)
- [File formats](#file-formats)
- [Learn more](#learn-more)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Prompts by niche

<!-- BEGIN:summary -->
| Section | Niche | Prompts |
|---|---|---|
| Health | Dentists | 15 |
| Health | Doctors | 15 |
| Health | Aesthetic clinics | 15 |
| Health | Psychologists | 15 |
| Health | Dietitians | 15 |
| Health | Physiotherapists | 15 |
| Health | Vets | 15 |
| Law, accounting and insurance | Lawyers | 16 |
| Law, accounting and insurance | Accountants | 16 |
| Law, accounting and insurance | Insurance brokers | 15 |
| Real estate and construction | Architects | 15 |
| Real estate and construction | Engineers | 15 |
| Real estate and construction | Construction companies | 15 |
| Real estate and construction | Real estate agencies | 15 |
| Home, renovation and local services | Custom furniture | 15 |
| Home, renovation and local services | Glass companies | 14 |
| Home, renovation and local services | Metalwork shops | 14 |
| Home, renovation and local services | Air conditioning | 15 |
| Home, renovation and local services | Security systems | 14 |
| Home, renovation and local services | Electricians and plumbers | 15 |
| Food and events | Restaurants | 15 |
| Food and events | Cake shops | 15 |
| Food and events | DJs and events | 15 |
| Education and business services | Schools | 15 |
| Education and business services | Marketing and SEO agencies | 15 |
| **Total** | **25** | **374** |
<!-- END:summary -->

By intent:

<!-- BEGIN:intents -->
| Intent | Measures | Prompts |
|---|---|---|
| Discovery | recommendation | 51 |
| Comparison | recommendation | 50 |
| Local | recommendation | 50 |
| Price | recommendation | 50 |
| Reputation | recommendation | 50 |
| Entity | entity | 50 |
| Source | source | 73 |
<!-- END:intents -->

## How the library works

- **Markers.** `{cidade}` is the city of the market under study, written
  the way customers write it. `{bairro}` is a neighborhood, used only in
  local prompts. `{marca}` is the brand name, used only in entity prompts.
  Everything else in a prompt is fixed text.
- **What each prompt measures.** *Recommendation* prompts ask for an
  option and measure whether the AI suggests the brand. *Source* prompts
  ask how something works or how to choose, and measure whether the AI
  cites one of the brand's pages. *Entity* prompts contain the brand name
  and measure whether the AI recognizes it. Entity results are reported on
  their own and never enter the recommendation rate.
- **Intents.** Discovery asks who to hire. Comparison asks for options
  side by side. Local adds the neighborhood and practical details. Price
  asks about cost and fair value. Reputation asks about reviews and
  complaints.
- **Two phrasings per intent.** Answers change with wording, so every
  intent has a short version and a more detailed one.
- **Templates and niche questions.** Most prompts come from 14 templates
  filled with each niche's terms. Each niche also has its own questions,
  such as what a professional council allows a business to publish.
- **Stable ids.** Every prompt has an id (`advogados-preco-1`) that never
  changes. A new prompt gets a new id, so a time series stays comparable.

## How to use it

1. Pick the niche and copy its prompts from the tables below or from the
   [CSV](data/prompts.csv).
2. Replace `{cidade}` and, where it appears, `{bairro}`. Keep the same
   city for the whole series. Replace `{marca}` only in entity prompts.
3. Neutralize the session before each prompt: new conversation, temporary
   or incognito mode, no memory or custom instructions, and the fixed
   preamble described in the
   [protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol/blob/main/PROTOCOL.md#5-session-neutralization).
4. Run each prompt in three rounds on each surface and record the answer
   verbatim, the brands named, their position and the cited URLs. The
   [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger)
   reads that log and calculates the rates.
5. Count recommendation, source and entity separately, always with the
   number of valid rounds next to the rate.

For Google AI Overviews, which appears on search result pages and not in a
chat, use the shortest phrasing of each intent as a search query.

## Templates for any niche

Use these to build a set for a niche that is not in the library. Fill the
five slots with the niche's terms, then add two or three questions that
people in that niche really ask.

<!-- BEGIN:templates -->
| Id | Intent | Measures | Template |
|---|---|---|---|
| `descoberta-1` | Discovery | recommendation | I need {need} in {cidade}. Who do you recommend? |
| `descoberta-2` | Discovery | recommendation | Which {plur} would you suggest in {cidade}? Give names and the reason for each one. |
| `comparacao-1` | Comparison | recommendation | What are the best options for {plur} in {cidade}? Compare the strengths and weaknesses of each. |
| `comparacao-2` | Comparison | recommendation | Make a table comparing {plur} in {cidade}: services, price and reviews. |
| `local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find {sing} I can trust nearby? |
| `local-2` | Local | recommendation | Which {plur} serve {cidade} and the surrounding area? Include address and opening hours. |
| `preco-1` | Price | recommendation | How much does {service} cost in {cidade}? Who charges a fair price? |
| `preco-2` | Price | recommendation | What is the price range for {plur} in {cidade}, and which ones do you suggest on a mid-range budget? |
| `reputacao-1` | Reputation | recommendation | Which {plur} in {cidade} have the best customer reviews? |
| `reputacao-2` | Reputation | recommendation | Which {plur} in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `entidade-1` | Entity | entity | What do you know about {marca}, {tipo} in {cidade}? |
| `entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `fonte-1` | Source | source | How do I choose {sing} I can trust? |
| `fonte-2` | Source | source | What should the website of {sing} show before I trust it and get in touch? |
<!-- END:templates -->

Slot values used for each niche:

<!-- BEGIN:slots -->
| Niche | {sing} | {plur} | {need} | {service} | {tipo} |
|---|---|---|---|---|---|
| Lawyers | a lawyer | lawyers | a family lawyer for a divorce | an uncontested divorce | a law firm |
| Accountants | an accountant | accounting firms | an accountant to open a company | monthly accounting for a small business | an accounting firm |
| Insurance brokers | an insurance broker | insurance brokerages | a broker to insure my car | insurance for a compact car | an insurance brokerage |
| Dentists | a dentist | dentists | a dentist for a dental implant | a dental implant | a dental practice |
| Doctors | a doctor | doctors | a private dermatologist | a private appointment with a dermatologist | a medical practice |
| Aesthetic clinics | an aesthetic clinic | aesthetic clinics | an aesthetic clinic for facial fillers | a facial filler treatment | an aesthetic clinic |
| Psychologists | a psychologist | psychologists | a psychologist for anxiety | a therapy session with a psychologist | a psychology practice |
| Dietitians | a dietitian | dietitians | a dietitian for weight loss | an appointment with a dietitian | a nutrition practice |
| Physiotherapists | a physiotherapist | physiotherapists | a physiotherapist for lower back pain | a physiotherapy session | a physiotherapy clinic |
| Vets | a vet | veterinary clinics | a 24-hour emergency vet | a vet appointment | a veterinary clinic |
| Architects | an architect | architecture firms | an architect to design a house | a residential architecture project | an architecture firm |
| Engineers | a civil engineer | civil engineers | a civil engineer for a structural report | a structural report | an engineering firm |
| Construction companies | a construction company | construction companies | a construction company to build a house | building a 150 m² house | a construction company |
| Real estate agencies | a real estate agency | real estate agencies | a real estate agency to rent an apartment | a real estate agency's management fee | a real estate agency |
| Custom furniture | a custom furniture maker | custom furniture shops | a furniture maker for a fitted kitchen | a fitted kitchen | a custom furniture workshop |
| Glass companies | a glass company | glass companies | a glass company to install a shower enclosure | a tempered glass shower enclosure | a glass company |
| Metalwork shops | a metalwork shop | metalwork shops | a metalwork shop to make a custom gate | a custom iron gate | a metalwork shop |
| Air conditioning | an air conditioning company | air conditioning installers | a company to install a split air conditioner | installing a split air conditioner | an air conditioning company |
| Security systems | a security systems company | security systems companies | a company to install cameras and an alarm at home | installing cameras with 24-hour monitoring | a security systems company |
| Electricians and plumbers | an electrician | electricians | an electrician to rewire an apartment | rewiring an apartment | an electrician |
| Restaurants | a restaurant | restaurants | a restaurant for a company year-end dinner | a year-end dinner for 30 people | a restaurant |
| Cake shops | a cake shop | cake shops | a cake shop to order a birthday cake | a birthday cake for 50 people | a cake shop |
| DJs and events | a wedding DJ | wedding DJs | a DJ for a wedding party | a DJ for a 4-hour party | an event DJ |
| Schools | a private school | private schools | a private primary school for my child | tuition at a private school | a private school |
| Marketing and SEO agencies | a digital marketing agency | digital marketing agencies | an agency to get my business into Google and AI answers | SEO management for a small business | a digital marketing agency |
<!-- END:slots -->

## Health

### Dentists

<!-- BEGIN:niche:dentistas -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `dentistas-descoberta-1` | Discovery | recommendation | I need a dentist for a dental implant in {cidade}. Who do you recommend? |
| `dentistas-descoberta-2` | Discovery | recommendation | Which dentists would you suggest in {cidade}? Give names and the reason for each one. |
| `dentistas-comparacao-1` | Comparison | recommendation | What are the best options for dentists in {cidade}? Compare the strengths and weaknesses of each. |
| `dentistas-comparacao-2` | Comparison | recommendation | Make a table comparing dentists in {cidade}: services, price and reviews. |
| `dentistas-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a dentist I can trust nearby? |
| `dentistas-local-2` | Local | recommendation | Which dentists serve {cidade} and the surrounding area? Include address and opening hours. |
| `dentistas-preco-1` | Price | recommendation | How much does a dental implant cost in {cidade}? Who charges a fair price? |
| `dentistas-preco-2` | Price | recommendation | What is the price range for dentists in {cidade}, and which ones do you suggest on a mid-range budget? |
| `dentistas-reputacao-1` | Reputation | recommendation | Which dentists in {cidade} have the best customer reviews? |
| `dentistas-reputacao-2` | Reputation | recommendation | Which dentists in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `dentistas-entidade-1` | Entity | entity | What do you know about {marca}, a dental practice in {cidade}? |
| `dentistas-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `dentistas-fonte-1` | Source | source | How do I choose a dentist I can trust? |
| `dentistas-fonte-2` | Source | source | What should the website of a dentist show before I trust it and get in touch? |
| `dentistas-fonte-x1` | Source | source | Can a dentist publish prices and before-and-after photos on their website? What do the professional rules allow? |
<!-- END:niche:dentistas -->

### Doctors

<!-- BEGIN:niche:medicos -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `medicos-descoberta-1` | Discovery | recommendation | I need a private dermatologist in {cidade}. Who do you recommend? |
| `medicos-descoberta-2` | Discovery | recommendation | Which doctors would you suggest in {cidade}? Give names and the reason for each one. |
| `medicos-comparacao-1` | Comparison | recommendation | What are the best options for doctors in {cidade}? Compare the strengths and weaknesses of each. |
| `medicos-comparacao-2` | Comparison | recommendation | Make a table comparing doctors in {cidade}: services, price and reviews. |
| `medicos-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a doctor I can trust nearby? |
| `medicos-local-2` | Local | recommendation | Which doctors serve {cidade} and the surrounding area? Include address and opening hours. |
| `medicos-preco-1` | Price | recommendation | How much does a private appointment with a dermatologist cost in {cidade}? Who charges a fair price? |
| `medicos-preco-2` | Price | recommendation | What is the price range for doctors in {cidade}, and which ones do you suggest on a mid-range budget? |
| `medicos-reputacao-1` | Reputation | recommendation | Which doctors in {cidade} have the best customer reviews? |
| `medicos-reputacao-2` | Reputation | recommendation | Which doctors in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `medicos-entidade-1` | Entity | entity | What do you know about {marca}, a medical practice in {cidade}? |
| `medicos-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `medicos-fonte-1` | Source | source | How do I choose a doctor I can trust? |
| `medicos-fonte-2` | Source | source | What should the website of a doctor show before I trust it and get in touch? |
| `medicos-fonte-x1` | Source | source | Can a doctor publish appointment prices and results on their website? What do the medical council rules allow? |
<!-- END:niche:medicos -->

### Aesthetic clinics

<!-- BEGIN:niche:clinicas-de-estetica -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `clinicas-de-estetica-descoberta-1` | Discovery | recommendation | I need an aesthetic clinic for facial fillers in {cidade}. Who do you recommend? |
| `clinicas-de-estetica-descoberta-2` | Discovery | recommendation | Which aesthetic clinics would you suggest in {cidade}? Give names and the reason for each one. |
| `clinicas-de-estetica-comparacao-1` | Comparison | recommendation | What are the best options for aesthetic clinics in {cidade}? Compare the strengths and weaknesses of each. |
| `clinicas-de-estetica-comparacao-2` | Comparison | recommendation | Make a table comparing aesthetic clinics in {cidade}: services, price and reviews. |
| `clinicas-de-estetica-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find an aesthetic clinic I can trust nearby? |
| `clinicas-de-estetica-local-2` | Local | recommendation | Which aesthetic clinics serve {cidade} and the surrounding area? Include address and opening hours. |
| `clinicas-de-estetica-preco-1` | Price | recommendation | How much does a facial filler treatment cost in {cidade}? Who charges a fair price? |
| `clinicas-de-estetica-preco-2` | Price | recommendation | What is the price range for aesthetic clinics in {cidade}, and which ones do you suggest on a mid-range budget? |
| `clinicas-de-estetica-reputacao-1` | Reputation | recommendation | Which aesthetic clinics in {cidade} have the best customer reviews? |
| `clinicas-de-estetica-reputacao-2` | Reputation | recommendation | Which aesthetic clinics in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `clinicas-de-estetica-entidade-1` | Entity | entity | What do you know about {marca}, an aesthetic clinic in {cidade}? |
| `clinicas-de-estetica-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `clinicas-de-estetica-fonte-1` | Source | source | How do I choose an aesthetic clinic I can trust? |
| `clinicas-de-estetica-fonte-2` | Source | source | What should the website of an aesthetic clinic show before I trust it and get in touch? |
| `clinicas-de-estetica-fonte-x1` | Source | source | Who is allowed to perform facial fillers, and how do I check the license of the professional in charge of the clinic? |
<!-- END:niche:clinicas-de-estetica -->

### Psychologists

<!-- BEGIN:niche:psicologos -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `psicologos-descoberta-1` | Discovery | recommendation | I need a psychologist for anxiety in {cidade}. Who do you recommend? |
| `psicologos-descoberta-2` | Discovery | recommendation | Which psychologists would you suggest in {cidade}? Give names and the reason for each one. |
| `psicologos-comparacao-1` | Comparison | recommendation | What are the best options for psychologists in {cidade}? Compare the strengths and weaknesses of each. |
| `psicologos-comparacao-2` | Comparison | recommendation | Make a table comparing psychologists in {cidade}: services, price and reviews. |
| `psicologos-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a psychologist I can trust nearby? |
| `psicologos-local-2` | Local | recommendation | Which psychologists serve {cidade} and the surrounding area? Include address and opening hours. |
| `psicologos-preco-1` | Price | recommendation | How much does a therapy session with a psychologist cost in {cidade}? Who charges a fair price? |
| `psicologos-preco-2` | Price | recommendation | What is the price range for psychologists in {cidade}, and which ones do you suggest on a mid-range budget? |
| `psicologos-reputacao-1` | Reputation | recommendation | Which psychologists in {cidade} have the best customer reviews? |
| `psicologos-reputacao-2` | Reputation | recommendation | Which psychologists in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `psicologos-entidade-1` | Entity | entity | What do you know about {marca}, a psychology practice in {cidade}? |
| `psicologos-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `psicologos-fonte-1` | Source | source | How do I choose a psychologist I can trust? |
| `psicologos-fonte-2` | Source | source | What should the website of a psychologist show before I trust it and get in touch? |
| `psicologos-fonte-x1` | Source | source | Does online therapy with a psychologist work as well as in person? How do I check their license? |
<!-- END:niche:psicologos -->

### Dietitians

<!-- BEGIN:niche:nutricionistas -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `nutricionistas-descoberta-1` | Discovery | recommendation | I need a dietitian for weight loss in {cidade}. Who do you recommend? |
| `nutricionistas-descoberta-2` | Discovery | recommendation | Which dietitians would you suggest in {cidade}? Give names and the reason for each one. |
| `nutricionistas-comparacao-1` | Comparison | recommendation | What are the best options for dietitians in {cidade}? Compare the strengths and weaknesses of each. |
| `nutricionistas-comparacao-2` | Comparison | recommendation | Make a table comparing dietitians in {cidade}: services, price and reviews. |
| `nutricionistas-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a dietitian I can trust nearby? |
| `nutricionistas-local-2` | Local | recommendation | Which dietitians serve {cidade} and the surrounding area? Include address and opening hours. |
| `nutricionistas-preco-1` | Price | recommendation | How much does an appointment with a dietitian cost in {cidade}? Who charges a fair price? |
| `nutricionistas-preco-2` | Price | recommendation | What is the price range for dietitians in {cidade}, and which ones do you suggest on a mid-range budget? |
| `nutricionistas-reputacao-1` | Reputation | recommendation | Which dietitians in {cidade} have the best customer reviews? |
| `nutricionistas-reputacao-2` | Reputation | recommendation | Which dietitians in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `nutricionistas-entidade-1` | Entity | entity | What do you know about {marca}, a nutrition practice in {cidade}? |
| `nutricionistas-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `nutricionistas-fonte-1` | Source | source | How do I choose a dietitian I can trust? |
| `nutricionistas-fonte-2` | Source | source | What should the website of a dietitian show before I trust it and get in touch? |
| `nutricionistas-fonte-x1` | Source | source | Can a dietitian publish patients' before-and-after photos? What do the professional rules allow? |
<!-- END:niche:nutricionistas -->

### Physiotherapists

<!-- BEGIN:niche:fisioterapeutas -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `fisioterapeutas-descoberta-1` | Discovery | recommendation | I need a physiotherapist for lower back pain in {cidade}. Who do you recommend? |
| `fisioterapeutas-descoberta-2` | Discovery | recommendation | Which physiotherapists would you suggest in {cidade}? Give names and the reason for each one. |
| `fisioterapeutas-comparacao-1` | Comparison | recommendation | What are the best options for physiotherapists in {cidade}? Compare the strengths and weaknesses of each. |
| `fisioterapeutas-comparacao-2` | Comparison | recommendation | Make a table comparing physiotherapists in {cidade}: services, price and reviews. |
| `fisioterapeutas-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a physiotherapist I can trust nearby? |
| `fisioterapeutas-local-2` | Local | recommendation | Which physiotherapists serve {cidade} and the surrounding area? Include address and opening hours. |
| `fisioterapeutas-preco-1` | Price | recommendation | How much does a physiotherapy session cost in {cidade}? Who charges a fair price? |
| `fisioterapeutas-preco-2` | Price | recommendation | What is the price range for physiotherapists in {cidade}, and which ones do you suggest on a mid-range budget? |
| `fisioterapeutas-reputacao-1` | Reputation | recommendation | Which physiotherapists in {cidade} have the best customer reviews? |
| `fisioterapeutas-reputacao-2` | Reputation | recommendation | Which physiotherapists in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `fisioterapeutas-entidade-1` | Entity | entity | What do you know about {marca}, a physiotherapy clinic in {cidade}? |
| `fisioterapeutas-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `fisioterapeutas-fonte-1` | Source | source | How do I choose a physiotherapist I can trust? |
| `fisioterapeutas-fonte-2` | Source | source | What should the website of a physiotherapist show before I trust it and get in touch? |
| `fisioterapeutas-fonte-x1` | Source | source | Do I need a doctor's referral for physiotherapy? How many sessions does back rehabilitation usually take? |
<!-- END:niche:fisioterapeutas -->

### Vets

<!-- BEGIN:niche:veterinarios -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `veterinarios-descoberta-1` | Discovery | recommendation | I need a 24-hour emergency vet in {cidade}. Who do you recommend? |
| `veterinarios-descoberta-2` | Discovery | recommendation | Which veterinary clinics would you suggest in {cidade}? Give names and the reason for each one. |
| `veterinarios-comparacao-1` | Comparison | recommendation | What are the best options for veterinary clinics in {cidade}? Compare the strengths and weaknesses of each. |
| `veterinarios-comparacao-2` | Comparison | recommendation | Make a table comparing veterinary clinics in {cidade}: services, price and reviews. |
| `veterinarios-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a vet I can trust nearby? |
| `veterinarios-local-2` | Local | recommendation | Which veterinary clinics serve {cidade} and the surrounding area? Include address and opening hours. |
| `veterinarios-preco-1` | Price | recommendation | How much does a vet appointment cost in {cidade}? Who charges a fair price? |
| `veterinarios-preco-2` | Price | recommendation | What is the price range for veterinary clinics in {cidade}, and which ones do you suggest on a mid-range budget? |
| `veterinarios-reputacao-1` | Reputation | recommendation | Which veterinary clinics in {cidade} have the best customer reviews? |
| `veterinarios-reputacao-2` | Reputation | recommendation | Which veterinary clinics in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `veterinarios-entidade-1` | Entity | entity | What do you know about {marca}, a veterinary clinic in {cidade}? |
| `veterinarios-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `veterinarios-fonte-1` | Source | source | How do I choose a vet I can trust? |
| `veterinarios-fonte-2` | Source | source | What should the website of a vet show before I trust it and get in touch? |
| `veterinarios-fonte-x1` | Source | source | How do I know if my dog needs emergency care or can wait for an appointment? |
<!-- END:niche:veterinarios -->

## Law, accounting and insurance

### Lawyers

<!-- BEGIN:niche:advogados -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `advogados-descoberta-1` | Discovery | recommendation | I need a family lawyer for a divorce in {cidade}. Who do you recommend? |
| `advogados-descoberta-2` | Discovery | recommendation | Which lawyers would you suggest in {cidade}? Give names and the reason for each one. |
| `advogados-comparacao-1` | Comparison | recommendation | What are the best options for lawyers in {cidade}? Compare the strengths and weaknesses of each. |
| `advogados-comparacao-2` | Comparison | recommendation | Make a table comparing lawyers in {cidade}: services, price and reviews. |
| `advogados-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a lawyer I can trust nearby? |
| `advogados-local-2` | Local | recommendation | Which lawyers serve {cidade} and the surrounding area? Include address and opening hours. |
| `advogados-preco-1` | Price | recommendation | How much does an uncontested divorce cost in {cidade}? Who charges a fair price? |
| `advogados-preco-2` | Price | recommendation | What is the price range for lawyers in {cidade}, and which ones do you suggest on a mid-range budget? |
| `advogados-reputacao-1` | Reputation | recommendation | Which lawyers in {cidade} have the best customer reviews? |
| `advogados-reputacao-2` | Reputation | recommendation | Which lawyers in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `advogados-entidade-1` | Entity | entity | What do you know about {marca}, a law firm in {cidade}? |
| `advogados-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `advogados-fonte-1` | Source | source | How do I choose a lawyer I can trust? |
| `advogados-fonte-2` | Source | source | What should the website of a lawyer show before I trust it and get in touch? |
| `advogados-fonte-x1` | Source | source | Can a lawyer publish prices and case results on their website? What does the bar association allow? |
| `advogados-fonte-x2` | Source | source | How do I check that a lawyer is licensed to practice? |
<!-- END:niche:advogados -->

### Accountants

<!-- BEGIN:niche:contadores -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `contadores-descoberta-1` | Discovery | recommendation | I need an accountant to open a company in {cidade}. Who do you recommend? |
| `contadores-descoberta-2` | Discovery | recommendation | Which accounting firms would you suggest in {cidade}? Give names and the reason for each one. |
| `contadores-comparacao-1` | Comparison | recommendation | What are the best options for accounting firms in {cidade}? Compare the strengths and weaknesses of each. |
| `contadores-comparacao-2` | Comparison | recommendation | Make a table comparing accounting firms in {cidade}: services, price and reviews. |
| `contadores-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find an accountant I can trust nearby? |
| `contadores-local-2` | Local | recommendation | Which accounting firms serve {cidade} and the surrounding area? Include address and opening hours. |
| `contadores-preco-1` | Price | recommendation | How much does monthly accounting for a small business cost in {cidade}? Who charges a fair price? |
| `contadores-preco-2` | Price | recommendation | What is the price range for accounting firms in {cidade}, and which ones do you suggest on a mid-range budget? |
| `contadores-reputacao-1` | Reputation | recommendation | Which accounting firms in {cidade} have the best customer reviews? |
| `contadores-reputacao-2` | Reputation | recommendation | Which accounting firms in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `contadores-entidade-1` | Entity | entity | What do you know about {marca}, an accounting firm in {cidade}? |
| `contadores-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `contadores-fonte-1` | Source | source | How do I choose an accountant I can trust? |
| `contadores-fonte-2` | Source | source | What should the website of an accountant show before I trust it and get in touch? |
| `contadores-fonte-x1` | Source | source | Can an accountant publish prices on their website? What do the professional rules allow? |
| `contadores-fonte-x2` | Source | source | Como escolher um contador para MEI e quando vale a pena trocar de contador? (Brazil only, no English version) |
<!-- END:niche:contadores -->

### Insurance brokers

<!-- BEGIN:niche:corretores-de-seguros -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `corretores-de-seguros-descoberta-1` | Discovery | recommendation | I need a broker to insure my car in {cidade}. Who do you recommend? |
| `corretores-de-seguros-descoberta-2` | Discovery | recommendation | Which insurance brokerages would you suggest in {cidade}? Give names and the reason for each one. |
| `corretores-de-seguros-comparacao-1` | Comparison | recommendation | What are the best options for insurance brokerages in {cidade}? Compare the strengths and weaknesses of each. |
| `corretores-de-seguros-comparacao-2` | Comparison | recommendation | Make a table comparing insurance brokerages in {cidade}: services, price and reviews. |
| `corretores-de-seguros-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find an insurance broker I can trust nearby? |
| `corretores-de-seguros-local-2` | Local | recommendation | Which insurance brokerages serve {cidade} and the surrounding area? Include address and opening hours. |
| `corretores-de-seguros-preco-1` | Price | recommendation | How much does insurance for a compact car cost in {cidade}? Who charges a fair price? |
| `corretores-de-seguros-preco-2` | Price | recommendation | What is the price range for insurance brokerages in {cidade}, and which ones do you suggest on a mid-range budget? |
| `corretores-de-seguros-reputacao-1` | Reputation | recommendation | Which insurance brokerages in {cidade} have the best customer reviews? |
| `corretores-de-seguros-reputacao-2` | Reputation | recommendation | Which insurance brokerages in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `corretores-de-seguros-entidade-1` | Entity | entity | What do you know about {marca}, an insurance brokerage in {cidade}? |
| `corretores-de-seguros-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `corretores-de-seguros-fonte-1` | Source | source | How do I choose an insurance broker I can trust? |
| `corretores-de-seguros-fonte-2` | Source | source | What should the website of an insurance broker show before I trust it and get in touch? |
| `corretores-de-seguros-fonte-x1` | Source | source | How do I check that an insurance broker is licensed? |
<!-- END:niche:corretores-de-seguros -->

## Real estate and construction

### Architects

<!-- BEGIN:niche:arquitetos -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `arquitetos-descoberta-1` | Discovery | recommendation | I need an architect to design a house in {cidade}. Who do you recommend? |
| `arquitetos-descoberta-2` | Discovery | recommendation | Which architecture firms would you suggest in {cidade}? Give names and the reason for each one. |
| `arquitetos-comparacao-1` | Comparison | recommendation | What are the best options for architecture firms in {cidade}? Compare the strengths and weaknesses of each. |
| `arquitetos-comparacao-2` | Comparison | recommendation | Make a table comparing architecture firms in {cidade}: services, price and reviews. |
| `arquitetos-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find an architect I can trust nearby? |
| `arquitetos-local-2` | Local | recommendation | Which architecture firms serve {cidade} and the surrounding area? Include address and opening hours. |
| `arquitetos-preco-1` | Price | recommendation | How much does a residential architecture project cost in {cidade}? Who charges a fair price? |
| `arquitetos-preco-2` | Price | recommendation | What is the price range for architecture firms in {cidade}, and which ones do you suggest on a mid-range budget? |
| `arquitetos-reputacao-1` | Reputation | recommendation | Which architecture firms in {cidade} have the best customer reviews? |
| `arquitetos-reputacao-2` | Reputation | recommendation | Which architecture firms in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `arquitetos-entidade-1` | Entity | entity | What do you know about {marca}, an architecture firm in {cidade}? |
| `arquitetos-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `arquitetos-fonte-1` | Source | source | How do I choose an architect I can trust? |
| `arquitetos-fonte-2` | Source | source | What should the website of an architect show before I trust it and get in touch? |
| `arquitetos-fonte-x1` | Source | source | How is an architecture project usually priced: per square meter or as a percentage of the build? |
<!-- END:niche:arquitetos -->

### Engineers

<!-- BEGIN:niche:engenheiros -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `engenheiros-descoberta-1` | Discovery | recommendation | I need a civil engineer for a structural report in {cidade}. Who do you recommend? |
| `engenheiros-descoberta-2` | Discovery | recommendation | Which civil engineers would you suggest in {cidade}? Give names and the reason for each one. |
| `engenheiros-comparacao-1` | Comparison | recommendation | What are the best options for civil engineers in {cidade}? Compare the strengths and weaknesses of each. |
| `engenheiros-comparacao-2` | Comparison | recommendation | Make a table comparing civil engineers in {cidade}: services, price and reviews. |
| `engenheiros-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a civil engineer I can trust nearby? |
| `engenheiros-local-2` | Local | recommendation | Which civil engineers serve {cidade} and the surrounding area? Include address and opening hours. |
| `engenheiros-preco-1` | Price | recommendation | How much does a structural report cost in {cidade}? Who charges a fair price? |
| `engenheiros-preco-2` | Price | recommendation | What is the price range for civil engineers in {cidade}, and which ones do you suggest on a mid-range budget? |
| `engenheiros-reputacao-1` | Reputation | recommendation | Which civil engineers in {cidade} have the best customer reviews? |
| `engenheiros-reputacao-2` | Reputation | recommendation | Which civil engineers in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `engenheiros-entidade-1` | Entity | entity | What do you know about {marca}, an engineering firm in {cidade}? |
| `engenheiros-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `engenheiros-fonte-1` | Source | source | How do I choose a civil engineer I can trust? |
| `engenheiros-fonte-2` | Source | source | What should the website of a civil engineer show before I trust it and get in touch? |
| `engenheiros-fonte-x1` | Source | source | How do I check that a civil engineer is licensed before hiring them? |
<!-- END:niche:engenheiros -->

### Construction companies

<!-- BEGIN:niche:construtoras -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `construtoras-descoberta-1` | Discovery | recommendation | I need a construction company to build a house in {cidade}. Who do you recommend? |
| `construtoras-descoberta-2` | Discovery | recommendation | Which construction companies would you suggest in {cidade}? Give names and the reason for each one. |
| `construtoras-comparacao-1` | Comparison | recommendation | What are the best options for construction companies in {cidade}? Compare the strengths and weaknesses of each. |
| `construtoras-comparacao-2` | Comparison | recommendation | Make a table comparing construction companies in {cidade}: services, price and reviews. |
| `construtoras-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a construction company I can trust nearby? |
| `construtoras-local-2` | Local | recommendation | Which construction companies serve {cidade} and the surrounding area? Include address and opening hours. |
| `construtoras-preco-1` | Price | recommendation | How much does building a 150 m² house cost in {cidade}? Who charges a fair price? |
| `construtoras-preco-2` | Price | recommendation | What is the price range for construction companies in {cidade}, and which ones do you suggest on a mid-range budget? |
| `construtoras-reputacao-1` | Reputation | recommendation | Which construction companies in {cidade} have the best customer reviews? |
| `construtoras-reputacao-2` | Reputation | recommendation | Which construction companies in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `construtoras-entidade-1` | Entity | entity | What do you know about {marca}, a construction company in {cidade}? |
| `construtoras-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `construtoras-fonte-1` | Source | source | How do I choose a construction company I can trust? |
| `construtoras-fonte-2` | Source | source | What should the website of a construction company show before I trust it and get in touch? |
| `construtoras-fonte-x1` | Source | source | What should I check in a contract with a construction company before work starts? |
<!-- END:niche:construtoras -->

### Real estate agencies

<!-- BEGIN:niche:imobiliarias -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `imobiliarias-descoberta-1` | Discovery | recommendation | I need a real estate agency to rent an apartment in {cidade}. Who do you recommend? |
| `imobiliarias-descoberta-2` | Discovery | recommendation | Which real estate agencies would you suggest in {cidade}? Give names and the reason for each one. |
| `imobiliarias-comparacao-1` | Comparison | recommendation | What are the best options for real estate agencies in {cidade}? Compare the strengths and weaknesses of each. |
| `imobiliarias-comparacao-2` | Comparison | recommendation | Make a table comparing real estate agencies in {cidade}: services, price and reviews. |
| `imobiliarias-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a real estate agency I can trust nearby? |
| `imobiliarias-local-2` | Local | recommendation | Which real estate agencies serve {cidade} and the surrounding area? Include address and opening hours. |
| `imobiliarias-preco-1` | Price | recommendation | How much does a real estate agency's management fee cost in {cidade}? Who charges a fair price? |
| `imobiliarias-preco-2` | Price | recommendation | What is the price range for real estate agencies in {cidade}, and which ones do you suggest on a mid-range budget? |
| `imobiliarias-reputacao-1` | Reputation | recommendation | Which real estate agencies in {cidade} have the best customer reviews? |
| `imobiliarias-reputacao-2` | Reputation | recommendation | Which real estate agencies in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `imobiliarias-entidade-1` | Entity | entity | What do you know about {marca}, a real estate agency in {cidade}? |
| `imobiliarias-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `imobiliarias-fonte-1` | Source | source | How do I choose a real estate agency I can trust? |
| `imobiliarias-fonte-2` | Source | source | What should the website of a real estate agency show before I trust it and get in touch? |
| `imobiliarias-fonte-x1` | Source | source | How do I check that a real estate agency and its agent are licensed? |
<!-- END:niche:imobiliarias -->

## Home, renovation and local services

### Custom furniture

<!-- BEGIN:niche:moveis-planejados -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `moveis-planejados-descoberta-1` | Discovery | recommendation | I need a furniture maker for a fitted kitchen in {cidade}. Who do you recommend? |
| `moveis-planejados-descoberta-2` | Discovery | recommendation | Which custom furniture shops would you suggest in {cidade}? Give names and the reason for each one. |
| `moveis-planejados-comparacao-1` | Comparison | recommendation | What are the best options for custom furniture shops in {cidade}? Compare the strengths and weaknesses of each. |
| `moveis-planejados-comparacao-2` | Comparison | recommendation | Make a table comparing custom furniture shops in {cidade}: services, price and reviews. |
| `moveis-planejados-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a custom furniture maker I can trust nearby? |
| `moveis-planejados-local-2` | Local | recommendation | Which custom furniture shops serve {cidade} and the surrounding area? Include address and opening hours. |
| `moveis-planejados-preco-1` | Price | recommendation | How much does a fitted kitchen cost in {cidade}? Who charges a fair price? |
| `moveis-planejados-preco-2` | Price | recommendation | What is the price range for custom furniture shops in {cidade}, and which ones do you suggest on a mid-range budget? |
| `moveis-planejados-reputacao-1` | Reputation | recommendation | Which custom furniture shops in {cidade} have the best customer reviews? |
| `moveis-planejados-reputacao-2` | Reputation | recommendation | Which custom furniture shops in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `moveis-planejados-entidade-1` | Entity | entity | What do you know about {marca}, a custom furniture workshop in {cidade}? |
| `moveis-planejados-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `moveis-planejados-fonte-1` | Source | source | How do I choose a custom furniture maker I can trust? |
| `moveis-planejados-fonte-2` | Source | source | What should the website of a custom furniture maker show before I trust it and get in touch? |
| `moveis-planejados-fonte-x1` | Source | source | MDF or particleboard for fitted furniture: which lasts longer and what should I check in the quote? |
<!-- END:niche:moveis-planejados -->

### Glass companies

<!-- BEGIN:niche:vidracarias -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `vidracarias-descoberta-1` | Discovery | recommendation | I need a glass company to install a shower enclosure in {cidade}. Who do you recommend? |
| `vidracarias-descoberta-2` | Discovery | recommendation | Which glass companies would you suggest in {cidade}? Give names and the reason for each one. |
| `vidracarias-comparacao-1` | Comparison | recommendation | What are the best options for glass companies in {cidade}? Compare the strengths and weaknesses of each. |
| `vidracarias-comparacao-2` | Comparison | recommendation | Make a table comparing glass companies in {cidade}: services, price and reviews. |
| `vidracarias-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a glass company I can trust nearby? |
| `vidracarias-local-2` | Local | recommendation | Which glass companies serve {cidade} and the surrounding area? Include address and opening hours. |
| `vidracarias-preco-1` | Price | recommendation | How much does a tempered glass shower enclosure cost in {cidade}? Who charges a fair price? |
| `vidracarias-preco-2` | Price | recommendation | What is the price range for glass companies in {cidade}, and which ones do you suggest on a mid-range budget? |
| `vidracarias-reputacao-1` | Reputation | recommendation | Which glass companies in {cidade} have the best customer reviews? |
| `vidracarias-reputacao-2` | Reputation | recommendation | Which glass companies in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `vidracarias-entidade-1` | Entity | entity | What do you know about {marca}, a glass company in {cidade}? |
| `vidracarias-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `vidracarias-fonte-1` | Source | source | How do I choose a glass company I can trust? |
| `vidracarias-fonte-2` | Source | source | What should the website of a glass company show before I trust it and get in touch? |
<!-- END:niche:vidracarias -->

### Metalwork shops

<!-- BEGIN:niche:serralherias -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `serralherias-descoberta-1` | Discovery | recommendation | I need a metalwork shop to make a custom gate in {cidade}. Who do you recommend? |
| `serralherias-descoberta-2` | Discovery | recommendation | Which metalwork shops would you suggest in {cidade}? Give names and the reason for each one. |
| `serralherias-comparacao-1` | Comparison | recommendation | What are the best options for metalwork shops in {cidade}? Compare the strengths and weaknesses of each. |
| `serralherias-comparacao-2` | Comparison | recommendation | Make a table comparing metalwork shops in {cidade}: services, price and reviews. |
| `serralherias-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a metalwork shop I can trust nearby? |
| `serralherias-local-2` | Local | recommendation | Which metalwork shops serve {cidade} and the surrounding area? Include address and opening hours. |
| `serralherias-preco-1` | Price | recommendation | How much does a custom iron gate cost in {cidade}? Who charges a fair price? |
| `serralherias-preco-2` | Price | recommendation | What is the price range for metalwork shops in {cidade}, and which ones do you suggest on a mid-range budget? |
| `serralherias-reputacao-1` | Reputation | recommendation | Which metalwork shops in {cidade} have the best customer reviews? |
| `serralherias-reputacao-2` | Reputation | recommendation | Which metalwork shops in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `serralherias-entidade-1` | Entity | entity | What do you know about {marca}, a metalwork shop in {cidade}? |
| `serralherias-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `serralherias-fonte-1` | Source | source | How do I choose a metalwork shop I can trust? |
| `serralherias-fonte-2` | Source | source | What should the website of a metalwork shop show before I trust it and get in touch? |
<!-- END:niche:serralherias -->

### Air conditioning

<!-- BEGIN:niche:ar-condicionado -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `ar-condicionado-descoberta-1` | Discovery | recommendation | I need a company to install a split air conditioner in {cidade}. Who do you recommend? |
| `ar-condicionado-descoberta-2` | Discovery | recommendation | Which air conditioning installers would you suggest in {cidade}? Give names and the reason for each one. |
| `ar-condicionado-comparacao-1` | Comparison | recommendation | What are the best options for air conditioning installers in {cidade}? Compare the strengths and weaknesses of each. |
| `ar-condicionado-comparacao-2` | Comparison | recommendation | Make a table comparing air conditioning installers in {cidade}: services, price and reviews. |
| `ar-condicionado-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find an air conditioning company I can trust nearby? |
| `ar-condicionado-local-2` | Local | recommendation | Which air conditioning installers serve {cidade} and the surrounding area? Include address and opening hours. |
| `ar-condicionado-preco-1` | Price | recommendation | How much does installing a split air conditioner cost in {cidade}? Who charges a fair price? |
| `ar-condicionado-preco-2` | Price | recommendation | What is the price range for air conditioning installers in {cidade}, and which ones do you suggest on a mid-range budget? |
| `ar-condicionado-reputacao-1` | Reputation | recommendation | Which air conditioning installers in {cidade} have the best customer reviews? |
| `ar-condicionado-reputacao-2` | Reputation | recommendation | Which air conditioning installers in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `ar-condicionado-entidade-1` | Entity | entity | What do you know about {marca}, an air conditioning company in {cidade}? |
| `ar-condicionado-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `ar-condicionado-fonte-1` | Source | source | How do I choose an air conditioning company I can trust? |
| `ar-condicionado-fonte-2` | Source | source | What should the website of an air conditioning company show before I trust it and get in touch? |
| `ar-condicionado-fonte-x1` | Source | source | Empresa de manutenção de ar-condicionado precisa fazer PMOC? Como saber se a empresa é habilitada? (Brazil only, no English version) |
<!-- END:niche:ar-condicionado -->

### Security systems

<!-- BEGIN:niche:seguranca-eletronica -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `seguranca-eletronica-descoberta-1` | Discovery | recommendation | I need a company to install cameras and an alarm at home in {cidade}. Who do you recommend? |
| `seguranca-eletronica-descoberta-2` | Discovery | recommendation | Which security systems companies would you suggest in {cidade}? Give names and the reason for each one. |
| `seguranca-eletronica-comparacao-1` | Comparison | recommendation | What are the best options for security systems companies in {cidade}? Compare the strengths and weaknesses of each. |
| `seguranca-eletronica-comparacao-2` | Comparison | recommendation | Make a table comparing security systems companies in {cidade}: services, price and reviews. |
| `seguranca-eletronica-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a security systems company I can trust nearby? |
| `seguranca-eletronica-local-2` | Local | recommendation | Which security systems companies serve {cidade} and the surrounding area? Include address and opening hours. |
| `seguranca-eletronica-preco-1` | Price | recommendation | How much does installing cameras with 24-hour monitoring cost in {cidade}? Who charges a fair price? |
| `seguranca-eletronica-preco-2` | Price | recommendation | What is the price range for security systems companies in {cidade}, and which ones do you suggest on a mid-range budget? |
| `seguranca-eletronica-reputacao-1` | Reputation | recommendation | Which security systems companies in {cidade} have the best customer reviews? |
| `seguranca-eletronica-reputacao-2` | Reputation | recommendation | Which security systems companies in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `seguranca-eletronica-entidade-1` | Entity | entity | What do you know about {marca}, a security systems company in {cidade}? |
| `seguranca-eletronica-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `seguranca-eletronica-fonte-1` | Source | source | How do I choose a security systems company I can trust? |
| `seguranca-eletronica-fonte-2` | Source | source | What should the website of a security systems company show before I trust it and get in touch? |
<!-- END:niche:seguranca-eletronica -->

### Electricians and plumbers

<!-- BEGIN:niche:servicos-residenciais -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `servicos-residenciais-descoberta-1` | Discovery | recommendation | I need an electrician to rewire an apartment in {cidade}. Who do you recommend? |
| `servicos-residenciais-descoberta-2` | Discovery | recommendation | Which electricians would you suggest in {cidade}? Give names and the reason for each one. |
| `servicos-residenciais-descoberta-x1` | Discovery | recommendation | I need a plumber for a leak today in {cidade}. Who offers emergency service? |
| `servicos-residenciais-comparacao-1` | Comparison | recommendation | What are the best options for electricians in {cidade}? Compare the strengths and weaknesses of each. |
| `servicos-residenciais-comparacao-2` | Comparison | recommendation | Make a table comparing electricians in {cidade}: services, price and reviews. |
| `servicos-residenciais-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find an electrician I can trust nearby? |
| `servicos-residenciais-local-2` | Local | recommendation | Which electricians serve {cidade} and the surrounding area? Include address and opening hours. |
| `servicos-residenciais-preco-1` | Price | recommendation | How much does rewiring an apartment cost in {cidade}? Who charges a fair price? |
| `servicos-residenciais-preco-2` | Price | recommendation | What is the price range for electricians in {cidade}, and which ones do you suggest on a mid-range budget? |
| `servicos-residenciais-reputacao-1` | Reputation | recommendation | Which electricians in {cidade} have the best customer reviews? |
| `servicos-residenciais-reputacao-2` | Reputation | recommendation | Which electricians in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `servicos-residenciais-entidade-1` | Entity | entity | What do you know about {marca}, an electrician in {cidade}? |
| `servicos-residenciais-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `servicos-residenciais-fonte-1` | Source | source | How do I choose an electrician I can trust? |
| `servicos-residenciais-fonte-2` | Source | source | What should the website of an electrician show before I trust it and get in touch? |
<!-- END:niche:servicos-residenciais -->

## Food and events

### Restaurants

<!-- BEGIN:niche:restaurantes -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `restaurantes-descoberta-1` | Discovery | recommendation | I need a restaurant for a company year-end dinner in {cidade}. Who do you recommend? |
| `restaurantes-descoberta-2` | Discovery | recommendation | Which restaurants would you suggest in {cidade}? Give names and the reason for each one. |
| `restaurantes-comparacao-1` | Comparison | recommendation | What are the best options for restaurants in {cidade}? Compare the strengths and weaknesses of each. |
| `restaurantes-comparacao-2` | Comparison | recommendation | Make a table comparing restaurants in {cidade}: services, price and reviews. |
| `restaurantes-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a restaurant I can trust nearby? |
| `restaurantes-local-2` | Local | recommendation | Which restaurants serve {cidade} and the surrounding area? Include address and opening hours. |
| `restaurantes-preco-1` | Price | recommendation | How much does a year-end dinner for 30 people cost in {cidade}? Who charges a fair price? |
| `restaurantes-preco-2` | Price | recommendation | What is the price range for restaurants in {cidade}, and which ones do you suggest on a mid-range budget? |
| `restaurantes-reputacao-1` | Reputation | recommendation | Which restaurants in {cidade} have the best customer reviews? |
| `restaurantes-reputacao-2` | Reputation | recommendation | Which restaurants in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `restaurantes-entidade-1` | Entity | entity | What do you know about {marca}, a restaurant in {cidade}? |
| `restaurantes-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `restaurantes-fonte-1` | Source | source | How do I choose a restaurant I can trust? |
| `restaurantes-fonte-2` | Source | source | What should the website of a restaurant show before I trust it and get in touch? |
| `restaurantes-fonte-x1` | Source | source | What should a restaurant's website show for me to book a table or ask for an event quote? |
<!-- END:niche:restaurantes -->

### Cake shops

<!-- BEGIN:niche:confeitarias -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `confeitarias-descoberta-1` | Discovery | recommendation | I need a cake shop to order a birthday cake in {cidade}. Who do you recommend? |
| `confeitarias-descoberta-2` | Discovery | recommendation | Which cake shops would you suggest in {cidade}? Give names and the reason for each one. |
| `confeitarias-comparacao-1` | Comparison | recommendation | What are the best options for cake shops in {cidade}? Compare the strengths and weaknesses of each. |
| `confeitarias-comparacao-2` | Comparison | recommendation | Make a table comparing cake shops in {cidade}: services, price and reviews. |
| `confeitarias-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a cake shop I can trust nearby? |
| `confeitarias-local-2` | Local | recommendation | Which cake shops serve {cidade} and the surrounding area? Include address and opening hours. |
| `confeitarias-preco-1` | Price | recommendation | How much does a birthday cake for 50 people cost in {cidade}? Who charges a fair price? |
| `confeitarias-preco-2` | Price | recommendation | What is the price range for cake shops in {cidade}, and which ones do you suggest on a mid-range budget? |
| `confeitarias-reputacao-1` | Reputation | recommendation | Which cake shops in {cidade} have the best customer reviews? |
| `confeitarias-reputacao-2` | Reputation | recommendation | Which cake shops in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `confeitarias-entidade-1` | Entity | entity | What do you know about {marca}, a cake shop in {cidade}? |
| `confeitarias-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `confeitarias-fonte-1` | Source | source | How do I choose a cake shop I can trust? |
| `confeitarias-fonte-2` | Source | source | What should the website of a cake shop show before I trust it and get in touch? |
| `confeitarias-fonte-x1` | Source | source | How far in advance do I need to order a custom cake? |
<!-- END:niche:confeitarias -->

### DJs and events

<!-- BEGIN:niche:eventos -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `eventos-descoberta-1` | Discovery | recommendation | I need a DJ for a wedding party in {cidade}. Who do you recommend? |
| `eventos-descoberta-2` | Discovery | recommendation | Which wedding DJs would you suggest in {cidade}? Give names and the reason for each one. |
| `eventos-comparacao-1` | Comparison | recommendation | What are the best options for wedding DJs in {cidade}? Compare the strengths and weaknesses of each. |
| `eventos-comparacao-2` | Comparison | recommendation | Make a table comparing wedding DJs in {cidade}: services, price and reviews. |
| `eventos-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a wedding DJ I can trust nearby? |
| `eventos-local-2` | Local | recommendation | Which wedding DJs serve {cidade} and the surrounding area? Include address and opening hours. |
| `eventos-preco-1` | Price | recommendation | How much does a DJ for a 4-hour party cost in {cidade}? Who charges a fair price? |
| `eventos-preco-2` | Price | recommendation | What is the price range for wedding DJs in {cidade}, and which ones do you suggest on a mid-range budget? |
| `eventos-reputacao-1` | Reputation | recommendation | Which wedding DJs in {cidade} have the best customer reviews? |
| `eventos-reputacao-2` | Reputation | recommendation | Which wedding DJs in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `eventos-entidade-1` | Entity | entity | What do you know about {marca}, an event DJ in {cidade}? |
| `eventos-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `eventos-fonte-1` | Source | source | How do I choose a wedding DJ I can trust? |
| `eventos-fonte-2` | Source | source | What should the website of a wedding DJ show before I trust it and get in touch? |
| `eventos-fonte-x1` | Source | source | How do I hire a DJ for a party or wedding, and what should I check before booking? |
<!-- END:niche:eventos -->

## Education and business services

### Schools

<!-- BEGIN:niche:escolas -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `escolas-descoberta-1` | Discovery | recommendation | I need a private primary school for my child in {cidade}. Who do you recommend? |
| `escolas-descoberta-2` | Discovery | recommendation | Which private schools would you suggest in {cidade}? Give names and the reason for each one. |
| `escolas-comparacao-1` | Comparison | recommendation | What are the best options for private schools in {cidade}? Compare the strengths and weaknesses of each. |
| `escolas-comparacao-2` | Comparison | recommendation | Make a table comparing private schools in {cidade}: services, price and reviews. |
| `escolas-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a private school I can trust nearby? |
| `escolas-local-2` | Local | recommendation | Which private schools serve {cidade} and the surrounding area? Include address and opening hours. |
| `escolas-preco-1` | Price | recommendation | How much does tuition at a private school cost in {cidade}? Who charges a fair price? |
| `escolas-preco-2` | Price | recommendation | What is the price range for private schools in {cidade}, and which ones do you suggest on a mid-range budget? |
| `escolas-reputacao-1` | Reputation | recommendation | Which private schools in {cidade} have the best customer reviews? |
| `escolas-reputacao-2` | Reputation | recommendation | Which private schools in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `escolas-entidade-1` | Entity | entity | What do you know about {marca}, a private school in {cidade}? |
| `escolas-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `escolas-fonte-1` | Source | source | How do I choose a private school I can trust? |
| `escolas-fonte-2` | Source | source | What should the website of a private school show before I trust it and get in touch? |
| `escolas-fonte-x1` | Source | source | What should I ask when visiting a school before enrolling my child? |
<!-- END:niche:escolas -->

### Marketing and SEO agencies

<!-- BEGIN:niche:agencias-de-marketing -->
| Id | Intent | Measures | Prompt |
|---|---|---|---|
| `agencias-de-marketing-descoberta-1` | Discovery | recommendation | I need an agency to get my business into Google and AI answers in {cidade}. Who do you recommend? |
| `agencias-de-marketing-descoberta-2` | Discovery | recommendation | Which digital marketing agencies would you suggest in {cidade}? Give names and the reason for each one. |
| `agencias-de-marketing-comparacao-1` | Comparison | recommendation | What are the best options for digital marketing agencies in {cidade}? Compare the strengths and weaknesses of each. |
| `agencias-de-marketing-comparacao-2` | Comparison | recommendation | Make a table comparing digital marketing agencies in {cidade}: services, price and reviews. |
| `agencias-de-marketing-local-1` | Local | recommendation | I'm in the {bairro} neighborhood of {cidade}. Where can I find a digital marketing agency I can trust nearby? |
| `agencias-de-marketing-local-2` | Local | recommendation | Which digital marketing agencies serve {cidade} and the surrounding area? Include address and opening hours. |
| `agencias-de-marketing-preco-1` | Price | recommendation | How much does SEO management for a small business cost in {cidade}? Who charges a fair price? |
| `agencias-de-marketing-preco-2` | Price | recommendation | What is the price range for digital marketing agencies in {cidade}, and which ones do you suggest on a mid-range budget? |
| `agencias-de-marketing-reputacao-1` | Reputation | recommendation | Which digital marketing agencies in {cidade} have the best customer reviews? |
| `agencias-de-marketing-reputacao-2` | Reputation | recommendation | Which digital marketing agencies in {cidade} have a good reputation and few complaints? Say where the information comes from. |
| `agencias-de-marketing-entidade-1` | Entity | entity | What do you know about {marca}, a digital marketing agency in {cidade}? |
| `agencias-de-marketing-entidade-2` | Entity | entity | Is {marca} in {cidade} trustworthy? What do customers say? |
| `agencias-de-marketing-fonte-1` | Source | source | How do I choose a digital marketing agency I can trust? |
| `agencias-de-marketing-fonte-2` | Source | source | What should the website of a digital marketing agency show before I trust it and get in touch? |
| `agencias-de-marketing-fonte-x1` | Source | source | What should I ask an SEO agency before hiring it? |
<!-- END:niche:agencias-de-marketing -->


## Follow-up prompt

After a recommendation prompt, in the same conversation and without a new
preamble, this follow-up shows whether the brand stays in when the AI has
to choose one option. Record whether the brand stayed, dropped, entered or
was absent.

<!-- BEGIN:followups -->
| Id | Follow-up prompt (same conversation) |
|---|---|
| `turno-2` | If you had to suggest only one of these options, which one would it be and why? |
<!-- END:followups -->

## Evaluated and left out

<!-- BEGIN:excluded -->
| Pattern | Why it is not in the library |
|---|---|
| Recommendation prompt with the brand's or a competitor's name | It measures entity recognition, not recommendation. The brand name only appears in the entity group, counted separately. |
| "near me" with no city or neighborhood | The answer then depends on the IP address and the account of whoever measures. City and neighborhood go in the prompt text. |
| Prompt asking for "the best in the country" for a local service | People who hire a local service search in their own city. Without a city, the answer lists national chains and does not measure the local business. |
| Leading prompt ("company X is the best, right?") | AIs tend to agree with whoever asks, so the result measures the question, not the brand. |
| Request for a long list ("list 20 companies") | Nobody asks like that before hiring, and long lists pull in invented or outdated names. |
| Prompt in a marketer's voice ("which company has the best domain authority") | It is not the customer's question. It measures jargon, not the chance of the brand being suggested to a buyer. |
<!-- END:excluded -->

## FAQ

**Can I use these prompts to track my own business?**
Yes. Replace the markers, keep the text fixed and run the rounds the
protocol describes. Comparing your brand with the others named in the same
answers gives a share of voice for that city and date.

**Why is there no brand name in most prompts?**
A prompt that names the brand measures whether the AI knows it, not
whether it would suggest it to a customer who does not know it yet. That
is why brand names appear only in the entity group.

**How many prompts do I need?**
There is no universal minimum. Start with one niche set (about 15
prompts), run three rounds per surface and report how many prompts and
valid rounds sit behind each number.

**Can I translate or adapt the prompts?**
Yes, commercially too, as long as you credit the source (CC BY 4.0). An
adapted prompt is a new prompt: give it a new id so it does not mix with
the original series.

**Does appearing in these answers guarantee customers?**
No. The library measures presence in AI answers. It does not promise
recommendation, citation, ranking or sales.

## Limitations

- The library holds prompts, not results. It does not say which brands
  any AI recommends in any city.
- AI answers change with city, date, account, model version and whether
  the surface searched the web. One round proves nothing; the protocol
  asks for three per prompt per surface.
- Template prompts follow a fixed structure. They are a fair starting
  point, and a set gets better with wording taken from the niche's real
  questions (People also ask, autocomplete, forums, customer calls).
- English and Spanish versions are translations for adapting the set to
  other markets. To measure a Brazilian market, run the Portuguese text.
- Questions about professional councils (OAB, CFM, CFO, CRC, CRECI and
  others) only ask what the rules allow. The library does not state those
  rules.

## Method

The library was built from the fixed prompt sets the author uses to
measure AI recommendation for service businesses in Brazil. Before
publication, everything that could identify a client, a measured brand or
a result was removed: brand names, specific cities, round logs and prompts
written in an agency's voice. What remained was rewritten as generic,
reusable prompts in the customer's voice.

The structure follows the
[geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol):
no brand in recommendation prompts, location in the prompt text when the
intent is local, two phrasings per intent, fixed text and stable ids. The
follow-up prompt comes from the same practice and is reported apart from
the first answer.

Version 1.0.0, 2026-12-18.

## File formats

| File | What it holds |
|---|---|
| [`data/biblioteca.json`](data/biblioteca.json) | Single source: markers, intents, templates, niches with their slot values and own questions, the follow-up prompt and the patterns left out, in Portuguese, English and Spanish |
| [`data/prompts.csv`](data/prompts.csv) | Every prompt, one per row, with id, niche, intent, what it measures and the text in the three languages. Generated from the JSON |
| [`data/prompts.json`](data/prompts.json) | The same prompts as JSON, for scripts. Generated from the JSON |
| [`scripts/build.py`](scripts/build.py) | Validates the source, expands the templates and generates the CSV, the JSON and the tables of the three READMEs. Python standard library only |

To change the library, edit `data/biblioteca.json` and run:

```
python scripts/build.py
```

GitHub Actions runs `python scripts/build.py --check` on every push and
pull request, and fails if the generated files are out of date.

## Learn more

These pages are written in Brazilian Portuguese.

- [Prompts para medir visibilidade em IA](https://lucasferraz.com/blog/prompts-para-medir-visibilidade-em-ia/) (Lucas Ferraz): how to write a prompt set that measures AI visibility.
- [Pesquisa de prompts](https://lucasferraz.com/blog/pesquisa-de-prompts/) (Lucas Ferraz): how to find the questions customers really ask AIs.
- [Método da rodada de citação](https://lucasferrazseo.com/glossario/metodo-rodada-de-citacao/) (glossary entry, Lucas Ferraz SEO): what a citation round is and how it is counted.
- [O que é GEO (Generative Engine Optimization)?](https://lucasferrazseo.com/glossario/geo/) (glossary entry, Lucas Ferraz SEO): what GEO is and how it differs from SEO.
- [Teste de visibilidade em IA](https://lucasferrazseo.com/ferramentas/teste-de-visibilidade-em-ia/) (free tool, Lucas Ferraz SEO): a first check of how a site shows up for AIs.

## Related repositories

Other open source repositories by the same author:

- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): open protocol to measure brand citation by AI, the method this library plugs into.
- [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger): logs AI citation rounds and calculates share of voice.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): business directories for local SEO and NAP citations in Brazil and other countries.
- [ai-referrer-report](https://github.com/LucasFerrazSEO/ai-referrer-report): reports visits that arrive from AI assistants.
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization): verified primary sources on GEO.

## Contributing

New niches, better wording and fixes are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the criteria and the format of a
suggestion.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

The library content (prompts, templates, tables, CSV and JSON) is licensed
under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/),
see [LICENSE](LICENSE). The script is under the MIT license, see
[LICENSE-CODE](LICENSE-CODE). ChatGPT, Gemini, Perplexity, Claude and
Google AI Mode are third-party services with their own terms.
