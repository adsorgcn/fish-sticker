# Autocolantes de peixes para as espécies de peixes ornamentais do mundo

<img src="previews/header.webp" alt="fish-sticker: o conjunto piloto — betta, guppy, tetra-néon, acará-bandeira, peixinho-dourado, paulistinha, ramirezi, coridora" width="100%">

**A biblioteca aberta de autocolantes de peixes ornamentais do mundo de adsorgcn: peixes ornamentais organizados segundo a classificação global unificada (Catalogue of Life), um autocolante de contorno branco por espécie, com nomes dos peixes em várias línguas e dados de distribuição, comportamento e manutenção. [Descrição em chinês →](README.zh-Hans.md)**

[English](README.md) · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md) · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album: every ornamental fish, one sticker each. fishalbum.com" width="100%"></a>

**Veja a biblioteca completa em uso em [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker).** Fish Album é um guia gratuito de peixes construído sobre estes autocolantes: procure qualquer espécie pelo nome, veja de que aquário, água e companheiros de aquário ela precisa, e verifique os seus dados de manutenção antes de a comprar.

**Novo todos os dias: [Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish).** Uma pequena história de peixes por dia, construída sobre estes autocolantes: pares de espécies parecidas e como distingui-las, o peixe por trás de um nome, o que uma espécie realmente precisa num aquário doméstico.

Por [adsorgcn](https://github.com/adsorgcn). Esta biblioteca está a ser construída espécie a espécie, seguindo o [Catalogue of Life](https://www.catalogueoflife.org/) (através do GBIF Backbone), com cada nome de peixe verificado em confronto com o [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp), a autoridade para os nomes dos peixes — o mesmo papel que a AviList desempenha para as aves. O conjunto piloto cobre 12 das espécies de aquário mais mantidas, distribuídas por 6 ordens e 9 famílias, de água doce e marinhas. Cada espécie nos dados tem dados estruturados: taxonomia, nomes, IDs de várias bases de dados, origem e dados de manutenção que um aquarista pode usar; cada espécie terminada tem um autocolante.

> **Lançamento piloto (v0.2.0).** 12 espécies estão nos dados; 9 autocolantes estão feitos (8 revistos `final`, 1 `draft`). Os números neste README são os números reais que estão hoje em [`data/`](data/) e crescem com cada lote. A estrutura, o licenciamento e o pipeline são definitivos — apenas a cobertura é jovem.

![9 stickers from 6 fish orders](previews/hero.webp)

**Gerados por IA, e cada ficheiro o diz.** Cada ficheiro de autocolante contém metadados XMP/IPTC que afirmam que se trata de uma ilustração gerada por IA, não de uma fotografia (IPTC Digital Source Type `trainedAlgorithmicMedia`), que foi revisto em confronto com fotografias de referência por um revisor de IA e pode conter erros, a licença, e uma ligação de volta a este repositório.

**Licença em resumo:** os autocolantes estão licenciados sob [CC BY 4.0](LICENSE.md): use-os para qualquer coisa, incluindo trabalho comercial, edição e redistribuição, desde que credite fish-sticker com uma ligação a este repositório. Os dados são MIT, e as partes de terceiros estão listadas em [NOTICE](NOTICE.md).

## Use um autocolante numa só linha

Cada autocolante é servido pelo CDN jsDelivr (CORS ativado), por isso pode colocá-lo diretamente numa página:

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

Para procurar um peixe pelo nome, carregue [`data/stickers.json`](data/stickers.json) (nome científico, inglês e chinês, caminho do ficheiro e a página da espécie em fishalbum.com para cada espécie). Os nomes em todas as línguas disponíveis estão em [`data/names.csv`](data/names.csv).

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## Peixe do dia

Um peixe novo no seu perfil do GitHub, blog ou página do Notion todos os dias. Cole esta linha em qualquer ficheiro Markdown:

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

(O endpoint `today.svg` entra em funcionamento com o site fishalbum.com; a escolha diária já roda pelos autocolantes terminados.)

## Galeria

### Ciclídeos · *Cichlidae* — 2 espécies

<img src="previews/families/cichlidae.webp" alt="Autocolantes de ciclídeos" width="100%">

### Carpas e peixinhos · *Cyprinidae* — 2 espécies

<img src="previews/families/cyprinidae.webp" alt="Autocolantes de ciprinídeos" width="100%">

### Guramis · *Osphronemidae* — 1 espécie

<img src="previews/families/osphronemidae.webp" alt="Autocolantes de guramis" width="100%">

### Vivíparos · *Poeciliidae* — 1 espécie

<img src="previews/families/poeciliidae.webp" alt="Autocolantes de vivíparos" width="100%">

### Caracídeos · *Characidae* — 1 espécie

<img src="previews/families/characidae.webp" alt="Autocolantes de caracídeos" width="100%">

### Bagres blindados · *Callichthyidae* — 1 espécie

<img src="previews/families/callichthyidae.webp" alt="Autocolantes de bagres blindados" width="100%">

### Donzelas · *Pomacentridae* — 1 espécie

<img src="previews/families/pomacentridae.webp" alt="Autocolantes de donzelas" width="100%">

### Um de cada ordem

<img src="previews/orders.webp" alt="Um autocolante de cada uma das 6 ordens" width="100%">

## O que há dentro

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | Um autocolante transparente por espécie, com contorno branco, cerca de 1,000 px no lado maior |
| `data/species.json` | Um registo por espécie, o conjunto de dados completo: taxonomia, nomes, IDs, distribuição, características, dados de manutenção, estado de conservação, o autocolante e a sua fonte. Referência dos campos: [data/README.md](data/README.md) |
| `data/species.csv` | O mesmo, achatado para folhas de cálculo |
| `data/names.csv` | Nomes em todas as línguas que o conjunto de dados tem (inglês, chinês simplificado e tradicional por enquanto — o conjunto de colunas cresce com os dados) |
| `data/languages.json` | Os códigos de língua usados nos dados de nomes |
| `data/care-guide.zh-Hans.json` | Notas do guia de manutenção em chinês (aspeto, manutenção, companheiros de aquário, pontos de atenção) para cada espécie do conjunto de dados, CC BY-SA 4.0 |

Um registo tem este aspeto (nomes abreviados):

```json
{
  "id": "Betta_splendens",
  "scientificName": "Betta splendens",
  "authority": "Regan, 1909",
  "taxonomy": {"system": "Catalogue of Life / GBIF Backbone", "seq": 1, "order": "Perciformes", "family": "Osphronemidae", "familyEnglish": "Gouramis", "genus": "Betta"},
  "names": {"en": "Siamese fighting fish", "zh-Hans": "暹罗斗鱼", "zh-Hant": "暹羅鬥魚"},
  "ids": {"gbif": "2393998", "worms": null},
  "range": {"text": "Thailand and Indochina; shallow rice paddies and slow waters"},
  "traits": {"maxLengthCm": 6, "habitat": "rice paddies, slow streams and shallow ponds", "trophicNiche": "carnivore", "primaryLifestyle": "freshwater"},
  "care": {"minTankLiters": 20, "temperatureC": [24, 28], "ph": [6.0, 7.5], "temperament": "aggressive; males must be kept singly", "difficulty": "beginner", "minGroupSize": null},
  "conservation": {"iucn": null},
  "sticker": {
    "file": "stickers/Perciformes/Osphronemidae/Betta_splendens.webp",
    "kind": "ai-illustration",
    "reviewScore": 90,
    "meetsQualityBar": false,
    "license": "CC-BY-4.0",
    "reference": {"type": "none", "page": null, "license": null}
  }
}
```

## Cobertura

- **12 espécies** nos dados: 8 de água doce, 4 marinhas; 6 ordens, 9 famílias.
- **9 autocolantes feitos**: 8 `final` (passaram na revisão), 1 `draft` (o betta — gerado antes de existir o passo do painel de referência, mantido como rascunho até ser refeito com fotografias).
- **3 espécies à espera**: blue tang, blue-green chromis, mandarinfish.
- Nomes em **3 línguas** por enquanto; a tabela de nomes foi feita para crescer exatamente como a da biblioteca de aves cresceu.

## Como os autocolantes foram feitos, e quão bons são

Cada autocolante é gerado a partir de um painel de fotografias de referência da espécie real (observações do iNaturalist com licença CC), numa pose padrão de perfil lateral sobre um fundo verde (green screen), depois recortado, dotado do seu contorno branco, e pontuado por um segundo revisor de IA em confronto com as fotografias em cinco pontos: identificação (tem de ser perfeita), padrão, cor, forma e execução. Os 8 autocolantes terminados pontuam 90–100 de 100, com uma média de 96 — e o revisor é uma IA, não um ictiólogo, por isso as pontuações significam «verificado», não «certificado». Até agora, uma geração em nove foi rejeitada por completo (um peixinho-dourado desenhado com a forma de corpo errada) e refeita. O método completo, os prompts reais e o que aprendemos estão em [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md).

## Sobre as fotografias de referência

As fotografias de referência não fazem parte deste repositório. O registo de dados de cada autocolante indica a observação de onde veio o seu painel, o fotógrafo e a licença da fotografia. Se é fotógrafo e acredita que um autocolante deriva da sua fotografia de uma forma a que se opõe, abra uma issue de remoção — o autocolante será regenerado a partir de outras referências ou removido no prazo de 7 dias.

## Use-o

Os ficheiros brutos podem ser carregados diretamente:

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

O repositório tem cerca de 6 MB neste piloto. Para obter apenas os dados e alguns autocolantes:

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## Usado por

- [fishalbum.com](https://fishalbum.com) — o guia complementar, construído sobre esta biblioteca.
- Está a usar estes autocolantes na sua app, site, livro ou vídeo? Abra uma issue e listá-lo-emos aqui — com crédito à biblioteca de aves abaixo, cuja lista «Usado por» é aquilo em que uma biblioteca aberta de autocolantes se transforma ao crescer.

## Créditos

A estrutura, o modelo de licenciamento e a abordagem de distribuição aberta seguem [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) de [Huashu (花叔)](https://github.com/alchaincyf) — a biblioteca de aves da qual este projeto é a contraparte em peixes, construída com agradecimento e sem qualquer conteúdo copiado. Taxonomia: Catalogue of Life / GBIF (CC BY 4.0), verificada em confronto com Eschmeyer's Catalog of Fishes (California Academy of Sciences); IDs marinhos: WoRMS (CC BY 4.0). Fotografias de referência: observadores do iNaturalist, creditados por autocolante nos dados. Dados de manutenção: escritos para este projeto.
