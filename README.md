# Licencee

Gerador de contratos de licença de beats em PDF. Escolhes o tipo de licença, preenches os dados do cliente e o programa gera o contrato pronto, com a assinatura do licenciante já incluída e a data do dia preenchida automaticamente.

Feito em Python, com interface web local (Streamlit).

## O que faz

- Gera o contrato em PDF a partir de um modelo HTML (`contrato.html`).
- Permite escolher entre 5 tipos de licença, cada um com o seu preço e as suas limitações de uso.
- Preenche automaticamente a data por extenso em português (ex.: "quinta-feira, 08 de Outubro de 2026") e a data curta (`08/10/2026`).
- Insere a assinatura do licenciante (`assinatura.png`) directamente no PDF.
- Guarda os contratos na pasta `output/`.
- Permite descarregar o PDF logo a seguir a gerá-lo.

## Tipos de licença

| Licença | Valor | Tipo |
|---|---|---|
| Basic | R$ 105 | Não-exclusiva |
| Premium | R$ 150 | Não-exclusiva |
| Unlimited | R$ 300 | Não-exclusiva |
| Exclusiva | a partir de R$ 450 | Exclusiva |
| Exclusivo por encomenda | R$ 250 a R$ 300 | Exclusiva |

Nas licenças com preço fixo o valor aparece já definido; nas restantes podes escolher o valor dentro do intervalo permitido.

Os limites de cada licença (cópias, videoclipes, visualizações, estações de rádio) ficam no dicionário `LICENCAS`, no `app.py`. Neste momento só os da Premium estão preenchidos (1.000.000 de cópias, 1 videoclipe com até 1.000.000 de visualizações, 2 estações de rádio).

## Estrutura do projecto

```
Licencee/
├── app.py            # interface (Streamlit) e geração do PDF
├── contrato.html     # modelo do contrato (Jinja2 + CSS)
├── assinatura.png    # assinatura com fundo transparente
├── README.md
└── output/           # contratos gerados (criada automaticamente)
```

## Requisitos

- Python 3.12 ou superior
- [Streamlit](https://streamlit.io/), [Jinja2](https://jinja.palletsprojects.com/) e [WeasyPrint](https://weasyprint.org/)

```bash
py -m pip install streamlit jinja2 weasyprint
```

### WeasyPrint no Windows

O WeasyPrint precisa das bibliotecas GTK/Pango, que o pip não instala:

1. Instala o [MSYS2](https://www.msys2.org/).
2. No terminal **UCRT64** do MSYS2, corre:
   ```bash
   pacman -S mingw-w64-ucrt-x86_64-pango
   ```
3. No PowerShell, define a variável e abre um terminal novo:
   ```powershell
   setx WEASYPRINT_DLL_DIRECTORIES "C:\msys64\ucrt64\bin"
   ```
4. Confirma que funciona:
   ```bash
   py -m weasyprint --info
   ```

Se o nome de utilizador do Windows tiver acentos, o MSYS2 pode mostrar um erro ao actualizar a cache de fontes no fim da instalação. Se o `--info` funcionar, podes ignorá-lo.

## Como usar

Na pasta do projecto:

```bash
py -m streamlit run app.py
```

Abre-se uma página no navegador. Depois:

1. Preenche o nome do licenciado, o país e o nome do beat.
2. Escolhe o tipo de licença (e o valor, quando houver intervalo).
3. Clica em **Gerar contrato**.
4. O PDF fica em `output/` com o nome `Licenca_<tipo>_<beat>_<nome>.pdf`, e podes descarregá-lo na própria página.

## Como funciona o modelo

O `contrato.html` usa marcadores Jinja2 que o programa preenche:

| Marcador | Conteúdo |
|---|---|
| `{{ licenciado }}` | Nome do licenciado |
| `{{ pais }}` | País do licenciado |
| `{{ composicao }}` | Nome do beat |
| `{{ valor }}` | Valor da licença (R$) |
| `{{ tipo }}` | Tipo de licença escolhido |
| `{{ lic.copias }}`, `{{ lic.videoclipes }}`, `{{ lic.views }}`, `{{ lic.radios }}` | Limites do tipo escolhido |
| `{{ lic.exclusiva }}` | `True` nas licenças exclusivas (usado para o título e cláusulas) |
| `{{ data_extenso }}` | Data por extenso |
| `{{ data_curta }}` | Data em `dd/mm/aaaa` |
| `{{ assinatura_b64 }}` | Assinatura embutida no PDF |

A assinatura é embutida em base64 para não depender de caminhos de ficheiros.

## Adicionar ou alterar um tipo de licença

No `app.py`, edita o dicionário `LICENCAS`:

```python
"Nome da licença": {
    "min": 150, "max": 150,      # preço (min = max → valor fixo; max None → sem limite)
    "exclusiva": False,
    "copias": "1.000.000", "videoclipes": "1",
    "views": "1.000.000", "radios": "2",
},
```

Se uma cláusula só existir em certos tipos, no `contrato.html` envolve-a com `{% if lic.radios %} ... {% endif %}`.

## Por fazer

- Preencher os limites de uso dos tipos Basic, Unlimited, Exclusiva e Por encomenda.
- Adaptar as cláusulas das licenças exclusivas (direitos, publicação, exclusividade), que diferem das não-exclusivas.

## Notas

- O `assinatura.png` é pessoal: não o publiques num repositório público. Se usares Git, acrescenta ao `.gitignore`:
  ```
  assinatura.png
  output/
  ```
- Os contratos são gerados a partir de um modelo próprio. Convém que o texto das licenças seja revisto por alguém com conhecimento jurídico.