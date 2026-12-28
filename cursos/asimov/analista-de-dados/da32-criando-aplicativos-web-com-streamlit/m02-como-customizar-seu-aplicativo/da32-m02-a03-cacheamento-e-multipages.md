---
tipo: aula
curso: "Analista de Dados"
disciplina: "Criando Aplicativos Web com Streamlit"
modulo: "Como customizar seu aplicativo"
aula: 3
titulo: "Cacheamento e Multipages"
duracao: "07:06"
status: transcrita
conteudo_id: 1960
video_id: "58edb788-2112-419c-8960-a52d66536173"
temas: []
---

# Cacheamento e Multipages

[Analista de Dados](../../00-analista-de-dados.md) › [Criando Aplicativos Web com Streamlit](../da32-criando-aplicativos-web-com-streamlit.md) › [Como customizar seu aplicativo](da32-m02-como-customizar-seu-aplicativo.md)

← [Layout](../m02-como-customizar-seu-aplicativo/da32-m02-a02-layout.md) · [Componentes adicionais](../m02-como-customizar-seu-aplicativo/da32-m02-a04-componentes-adicionais.md) →

Material: <https://drive.google.com/file/d/10ODXxd2ug9uF1WrtrOFGKn7Id0Sdut3Q/view?usp=drive_link>

## Transcrição

**[00:00]** Pessoal, para fechar esse módulo básico aqui do Streamlit, eu quero apresentar para vocês o último componente, que são o caching, que é como a gente lida com o cachamento de informações aqui dentro. Só que para explicar o caching e utilizar, de repente, o caching do browser também, do próprio Streamlit, tem um outro componente que eu preciso explicar, que ia aparecer só no nosso projeto, mas eu decidi trazê-lo para cá, que é o multi-page apps. Como é que a gente constrói um aplicativo que tem múltiplas páginas? Porque entendendo multi-page apps, vocês vão entender como que o cache pode ser super útil para a gente poder compartilhar informações entre abas. Então, vamos lá, vamos voltar para o nosso código aqui. Primeiramente, o que eu vou fazer? Eu vou explicar para vocês como funciona o processo de criar uma aba extra aqui, para que vocês tenham múltiplas possibilidades de navegar nos arquivos de vocês. E aí, obviamente, como qualquer coisa do Streamlit, essa aqui também é muito fácil, basta a gente criar uma pasta pages e a gente colocaria novos arquivos aqui, por exemplo, test.py.

**[00:54]** Aliás, vamos botar um page2.py. Eu vou importar aqui o Streamlit. SST, e, claro, que é só isso, está feito. A gente já tem aqui duas páginas, ele já diferenciou para a gente aqui Spotify page1. O page2, reparem que ele não tem nada nem aqui e nem no nosso sidebar, só que como agora a gente tem páginas, o sidebar vai ficar sempre aberto, mesmo que a gente não tenha especificado. Então, toda vez que uma página minha especificar sidebar, ele vai começar a colocar abaixo da definição de páginas e vai utilizar a parte central naturalmente. Então, com essa outra página aqui, vocês podem perguntar, mas como é que eu poderia acessar os dados que eu preenchi aqui, eu trabalhei aqui, aqui dentro?

**[01:39]** E aí que entra a primeira parte da técnica de cache, que eu vou começar com o SessionState. SessionState, toda vez que a gente tem uma aplicação web Streamlit rodando, para cada pessoa que entra nessa aplicação, é gravado para ela um state dela. Que vai guardar todas as informações que são pertinentes ao uso de cada um. Isso aqui é individualizado. Se eu subir a minha aplicação aqui agora, por exemplo, começar a fazer algumas alterações e eu passar esse link aqui para algum colega meu, por exemplo, e ele começar a utilizar lá, o que ele fizer lá não vai interferir na minha aplicação aqui, porque eu estou trabalhando dentro do meu state e ele trabalha dentro do state dele. Como é que a gente trabalha com esses valores? Como é que a gente compartilha dados no state? Eu venho aqui, vamos supor que eu queira compartilhar o DataFrame como um todo, o completo, eu poderia colocar st.SessionState, e isso aqui vai ter uma espécie de dicionário aqui dentro, que eu posso começar a colocar chaves e guardar qualquer tipo de informação que eu queira.

**[02:41]** Então, por exemplo, vou botar um df.spotify aqui dentro, guardar a minha informação df, e essa variável aqui agora pode ser acessível aqui dentro. Então, eu viria aqui e poderia pegar ela utilizando o st.SessionState e o nosso df.spotify. Então, reparem que eu gravei, carreguei o CSV dela aqui, joguei no meu state e simplesmente li ela aqui no page2. Se eu atualizo a minha página, eu já consigo ver o DataFrame aqui, porque ele foi passado através do state. Então, isso aqui é super útil para... Estou desempenhando algum tipo de operação aqui ou fiz de alguma forma algum processamento muito pesado nos meus dados aqui, sei lá, carreguei muitas linhas, consumi de um banco de dados muito pesado, fiz alguma operação de web scraping muito pesada e estou agregando com muitas APIs.

**[03:31]** Eu poderia guardar essa informação, jogar no state e não ter mais problemas quanto a isso. Então, states te guardem como isso, uma forma de vocês poderem persistir informações no browser. A outra possibilidade que a gente tem de trabalhar com states seria a gente decorar algumas funções utilizando os decoradores que a gente já viu lá no Dash ou que a gente também estudou nos primeiros cursos de Python aqui da plataforma, que é... Vamos supor que essa operação de leitura aqui seja muito pesada, como eu comentei anteriormente. Aqui eu poderia ter uma série de processos, uma extração, load, transformação desse dado aqui gigantesca, combina com muitos dados, faz alguma coisa que, de fato, demora muito tempo para ser rodada. Tem alguns tipos de dados que eu já trabalhei quando mexia no mercado financeiro, que às vezes eu ia ler, sei lá, 10 giga de cotações de mercado, só que demorava às vezes dois, três minutos para ler.

**[04:19]** É bastante coisa. Então, para não ficar o tempo inteiro lendo essa informação constantemente, às vezes a gente quer trabalhar com uma espécie de caching. Então, o que eu faço? Eu vou colocar a operação de leitura dentro de uma função chamada load data, por exemplo. Ela pode ter alguns parâmetros, no meu caso não vou ter nenhum. Posso guardar depois dentro de um state. Guardar essa informação dentro de um state. E vamos supor que isso aqui seja muito lento, eu poderia proteger essa operação aqui através do cache data. Ou seja, o string, ele vai associar que toda vez que vocês lerem essa função, ou até mesmo se vocês tiverem alguns parâmetros aqui e passarem algum parâmetro para ele, ele vai guardar essas informações e não vai sair executando essa função o tempo inteiro.

**[05:05]** Ele já vai retornar esse valor sempre que necessário. Então, vamos botar aqui um return def. Vamos colocar essa leitura do state para baixo, por exemplo. Vamos supor que só aqui esteja a operação pesada, por exemplo. A gente poderia aqui chamar o nosso load data aqui. E o string, ele vai fazer essa leitura guardar, só que não vai ficar reexecutando isso aqui toda vez, porque uma vez que ele já executou, ele guarda isso aqui na cache. Então, isso aqui funciona da mesma forma. Reparem que aqui vai dar um erro, porque eu preciso primeiro executar essa função. Aqui deu um outro errinho também. Ao longo do meu código, eu precisaria definir o df. Então, se eu botar aqui um df, vai ser igual ao load data. E aqui vai ser igual ao df, porque ele começou a apitar erros aqui de que nunca tinha visto nenhum df. Então, carregou o meu dado, conseguiu persistir aqui.

**[05:53]** Só que reparem que interessante. Eu vou simular uma operação pesada para vocês aqui, vocês vão entender como o cache funciona. Para isso, eu vou vir aqui, vou importar a biblioteca time do Python e eu vou dar um time.sleep, ou seja, eu vou fazer a minha função ficar parada, congelada por cinco segundos. E eu vou voltar no meu código, atualizar ele. Reparem que agora ele está carregando o nosso load data por cinco segundos, que é o tempo que eu congelei a tela. Carregou a minha informação, em que eu posso navegar naturalmente pelo nosso aplicativo. Só que se eu atualizo a tela de novo, ele já renderiza a função. Ele já entendeu que aqueles parâmetros que foram passados devolvem aquele valor e não precisa rodar tudo de novo. Então, a gente ganhou aqueles cinco segundos por conta do uso do cache. Então, espero que vocês tenham entendido nessa aula caching, tenham entendido páginas, tem a gente que está aqui espero que vocês tenham entendido nessa aula caching, tenham entendido páginas, tenham entendido a lógica total desse módulo aqui sobre como construir os gráficos, como que se dá a forma de disposição.

**[06:47]** A última aula desse curso, eu vou passar um pouquinho sobre alguns componentes, mas eles vão ficar bem claros para vocês quando a gente começar a montar os nossos projetos ao longo das próximas aulas, dos próximos projetos que vão entrar aqui na plataforma. Bom, então, até a próxima aula. Espero que estejam gostando tanto quanto eu estou gostando de gravar.

---

← [Layout](../m02-como-customizar-seu-aplicativo/da32-m02-a02-layout.md) · [Componentes adicionais](../m02-como-customizar-seu-aplicativo/da32-m02-a04-componentes-adicionais.md) →
