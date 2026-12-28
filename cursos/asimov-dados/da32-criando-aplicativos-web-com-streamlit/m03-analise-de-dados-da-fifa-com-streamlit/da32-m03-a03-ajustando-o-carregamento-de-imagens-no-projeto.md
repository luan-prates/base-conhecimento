---
tipo: material
curso: "Analista de Dados"
disciplina: "Criando Aplicativos Web com Streamlit"
modulo: "Análise de dados da FIFA com Streamlit"
aula: 3
titulo: "Ajustando o Carregamento de Imagens no Projeto FIFA com Streamlit"
duracao: ""
status: material
conteudo_id: 70524
video_id: ""
temas: []
---

# Ajustando o Carregamento de Imagens no Projeto FIFA com Streamlit

[Analista de Dados](../../00-analista-de-dados.md) › [Criando Aplicativos Web com Streamlit](../da32-criando-aplicativos-web-com-streamlit.md) › [Análise de dados da FIFA com Streamlit](da32-m03-analise-de-dados-da-fifa-com-streamlit.md)

← [View de jogadores e teams](../m03-analise-de-dados-da-fifa-com-streamlit/da32-m03-a02-view-de-jogadores-e-teams.md) · [Apresentação projeto – Deploy Streamlit Cloud](../m04-deploy-com-streamlit-cloud/da32-m04-a01-apresentacao-projeto-deploy-streamlit-cloud.md) →

Material: <https://drive.google.com/file/d/10ODXxd2ug9uF1WrtrOFGKn7Id0Sdut3Q/view?usp=drive_link>

## Conteúdo

Durante o desenvolvimento do projeto *Análise de Dados da FIFA com Streamlit*, utilizamos URLs externas para carregar imagens de jogadores, bandeiras e escudos diretamente nas tabelas da aplicação. Porém, algumas redes de distribuição de conteúdo (CDNs) começaram a bloquear requisições feitas por “navegadores desconhecidos”.

Essas CDNs verificam quem está fazendo a requisição por meio de um **header HTTP**, que consiste em um conjunto de informações enviadas junto com cada acesso. Um desses campos é o **User-Agent**, responsável por identificar o navegador ou aplicativo que está solicitando o recurso. Navegadores como Chrome, Firefox e Edge enviam User-Agents completos e reconhecidos; já o Python envia um User-Agent genérico ou até ausente, fazendo com que muitas CDNs classifiquem a requisição como suspeita e a bloqueiem.

Como resultado, as imagens deixam de carregar no Streamlit. Para corrigir isso, será necessário **enviar uma requisição personalizada** que inclua um User-Agent semelhante ao de um navegador real, garantindo que a CDN aceite o download. Além disso, a tabela utilizada no projeto conta com a `ImageColumn`, que exige uma estrutura específica para renderizar as imagens. Uma dessas exigências é que as imagens estejam em formato base64 para serem exibidas corretamente. Portanto, o processo de conversão também precisa ser incluído na solução.

---

#### **1. Instalação da biblioteca necessária**

Antes de aplicar as correções, instale a biblioteca `requests`, responsável por fazer requisições HTTP:

```
pip install requests
```

O `requests` é utilizado para baixar as imagens a partir de URLs e permite o envio de headers personalizados, como o User-Agent que imita um navegador real. Sem isso, muitas CDNs bloqueiam a requisição, impedindo o download da imagem.

---

#### **2. Ajuste no arquivo `players.py`**

No início do arquivo, insira o seguinte bloco:

```
@st.cache_data
def load_image_64(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    data = requests.get(url, headers=headers).content
    return "data:image/png;base64," + base64.b64encode(data).decode()
```

Essa função realiza três tarefas essenciais:

- Envia um header **User-Agent** típico de navegador, o que faz com que a CDN aceite a requisição e permita o download da imagem;
- Faz o download dos bytes da imagem usando `requests.get`, garantindo acesso mesmo quando o navegador padrão do Python seja bloqueado;
- Converte o conteúdo da imagem para base64, formato aceito pela `ImageColumn` do Streamlit para exibir imagens dentro da tabela;
- O decorador `@st.cache_data` evita downloads repetidos, acelerando a aplicação e reduzindo chamadas ao servidor externo;

Para exibir a imagem convertida, substitua o trecho:

```
st.image(player_stats["Photo"])
```

pelo trecho:

```
st.image(load_image_64(player_stats["Photo"]))
```

Esse comando exibe a imagem já processada e pronta para renderização, evitando erros de carregamento dentro do Streamlit.

---

#### **3. Ajuste no arquivo `teams.py`**

No topo do arquivo, insira a **mesma função `load_image_64` usada em `players.py`**.

Logo abaixo dela, adicione a função:

```
def preprocess_row(url):
    if isinstance(url, str) and url.startswith("http"):
        return load_image_64(url)
    return url
```

Essa função serve como um pré-processador das colunas que armazenam URLs;

- Ela verifica se o valor realmente é uma string que representa uma URL: 

   - Isso evita processar valores nulos, strings comuns ou objetos inesperados.
- Se for uma URL válida, converte automaticamente para base64 usando `load_image_64`;
- Caso não seja uma URL, simplesmente devolve o valor original, garantindo que nenhum dado incorreto seja alterado.

Ainda no arquivo `teams.py`, após definir `df_filtered`, conforme mostrado em aula, insira:

```
df_filtered["Photo"] = df_filtered["Photo"].apply(preprocess_row)
df_filtered["Flag"] = df_filtered["Flag"].apply(preprocess_row)
df_filtered["Club Logo"] = df_filtered["Club Logo"].apply(preprocess_row)
```

Esse trecho aplica a função `preprocess_row` a cada célula das colunas que contêm imagens. Isso é necessário porque:

- cada linha do DataFrame pode ter conteúdo diferente: URL, string normal, valor vazio etc.;
- somente as URLs devem ser convertidas para base64;
- a tabela utilizada no Streamlit só consegue renderizar imagens quando o conteúdo é fornecido está com uma estrutura suportada, especialmente dentro de colunas do tipo `ImageColumn`.

Assim, cada imagem é convertida corretamente, evitando falhas e garantindo que todas sejam exibidas na interface final.

---

← [View de jogadores e teams](../m03-analise-de-dados-da-fifa-com-streamlit/da32-m03-a02-view-de-jogadores-e-teams.md) · [Apresentação projeto – Deploy Streamlit Cloud](../m04-deploy-com-streamlit-cloud/da32-m04-a01-apresentacao-projeto-deploy-streamlit-cloud.md) →
