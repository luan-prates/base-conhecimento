---
tipo: aula
curso: "Analista de Dados"
disciplina: "Criando Aplicativos Web com Streamlit"
modulo: "Introdução ao Streamlit"
aula: 2
titulo: "Rodando o primeiro Dashboard"
duracao: "03:25"
status: transcrita
conteudo_id: 1964
video_id: "79093568-4a17-4ddd-9792-e5ffc4d524ac"
temas: []
---

# Rodando o primeiro Dashboard

[Analista de Dados](../../00-analista-de-dados.md) › [Criando Aplicativos Web com Streamlit](../da32-criando-aplicativos-web-com-streamlit.md) › [Introdução ao Streamlit](da32-m01-introducao-ao-streamlit.md)

← [Introdução ao Streamlit](../m01-introducao-ao-streamlit/da32-m01-a01-introducao-ao-streamlit.md) · [Apresentando dados no Streamlit](../m01-introducao-ao-streamlit/da32-m01-a03-apresentando-dados-no-streamlit.md) →

Material: <https://drive.google.com/file/d/10ODXxd2ug9uF1WrtrOFGKn7Id0Sdut3Q/view?usp=drive_link>

## Transcrição

**[00:00]** Então, pessoal, a gente já vai começar na biblioteca Streamlit aqui, colocando a mão na massa. Eu vou seguir nas próximas aulas bastante a documentação deles, vou explicar cada um dos componentes que a gente vai ter de maneira separada. E no fim desse curso, a gente vai desenvolver esse projeto aqui. Ele é um dashboard para poder visualizar estatísticas de jogadores de futebol no mundo inteiro, com base nos dados do FIFA, que é um jogo de computador. E vamos conseguir mostrar ali jogadores, vamos colocar aqui nesse DataFrame dessa forma, alterar o DataFrame para mostrar as informações de maneira mais visual aqui, com a pontuação do jogador, o valor de mercado, a remuneração dele. A gente vai ter alguns filtros que a gente vai poder controlar aqui na esquerda para selecionar clube, jogadores, vamos criar múltiplas páginas. É um projetinho bem grande, que vai ficar para a segunda parte do nosso projeto, porque nessa primeira parte, eu vou desenvolver com vocês uma análise em cima desse conjunto de dados aqui.

**[00:51]** É uma base de dados do Kaggle, de músicas do Spotify. Então, ele vai ter ali uma série de informações sobre muitas músicas, quantidade de likes, quantas pessoas já assistiram, que banda que toca, qual o álbum dela, e algumas estatísticas que o Spotify libera para a gente em relação à qualidade da música. Se ela é dançável, vamos dizer assim, se ela tem uma batida muito acelerada. A gente vai explorar esse conjunto de dados e mostrar, montar um dataset aqui, utilizando todo o passo a passo do Streaming. Então, vamos começar. Eu peço que vocês baixem a postila do curso, a gente vai entrar no primeiro projeto, que é o Spotify Dash. Já tem ali o nosso conjunto de dados. Eu vou começar sem nada aqui. E o primeiro passo que a gente vai ter que fazer, é claro, vou até fechar isso aqui por enquanto, é instalar o Streamlit.

**[01:37]** Então, espero que vocês já tenham configurado a AVS Code, tendo dado os primeiros passos no Python, naturalmente. Para instalar o Streamlit, vocês vão digitar pip ou pip3 install streamlit. Eu vou rodar aqui. No meu caso, o Streamlit já foi instalado, então não tem problema. E o que eu vou fazer, pessoal? Eu vou utilizar o pandas, aliás, pd.reads.sv, para ler esse nosso conjunto de dados aqui. É um método que a gente usa normalmente nos cursos de pandas. Vou definir uma variável aqui e vou mostrar quão rápido é de se criar um projeto de Streamlit, utilizando poucas linhas de código aqui. Em cinco linhas de código, vocês vão reparar que a gente já vai ter um dashboard rodando na nuvem para a gente, de forma muito simples, sem ter que ter nenhum outro tipo de configuração, sem ter que fazer todos aqueles importes, app, model, aquelas coisas que o Dash pedia.

**[02:28]** No Streamlit, as coisas são bem mais fáceis. Inclusive, ele já vai mostrar o meu DataFrame aqui. Simplesmente por soltar ele na tela, ele já entende que tem que ser plotado na tela naturalmente. Vai formatar como DataFrame ainda. Como é que a gente faz isso? Depois de ter instalado a biblioteca, a gente vai digitar streamlit run e o nome do meu arquivo aqui, que no caso é spotify.py, eu vou dar um enter. Isso aqui vai rodar. E ele abriu para mim um Dash nessa porta que foi especificada aqui, localhost 8502. Então, reparem que a gente já tem o nosso conjunto de dados aqui. Está aparecendo na forma de um DataFrame. Muito fácil, muito simples. Dependendo da forma como vocês estão linkando, ele já estaria disponível desse jeito até internamente dentro de um servidor de vocês com bastante facilidade.

**[03:13]** Nas próximas aulas, eu quero explorar um pouco dos conceitos, dos elementos que o Streamlit tem para poder, ao longo do tempo, customizando isso aqui. Mas o que mais chama a atenção aqui de longe é a simplicidade.

---

← [Introdução ao Streamlit](../m01-introducao-ao-streamlit/da32-m01-a01-introducao-ao-streamlit.md) · [Apresentando dados no Streamlit](../m01-introducao-ao-streamlit/da32-m01-a03-apresentando-dados-no-streamlit.md) →
