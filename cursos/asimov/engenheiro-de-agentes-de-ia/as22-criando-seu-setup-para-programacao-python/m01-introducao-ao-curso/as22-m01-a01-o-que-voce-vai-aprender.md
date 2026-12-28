---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando seu Setup para Programação Python"
modulo: "Introdução ao curso"
aula: 1
titulo: "O que você vai aprender"
duracao: "05:13"
status: transcrita
conteudo_id: 1027
video_id: "6aa854c7-316f-4896-a3ea-0d1e6ad7f385"
temas: []
---

# O que você vai aprender

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando seu Setup para Programação Python](../as22-criando-seu-setup-para-programacao-python.md) › [Introdução ao curso](as22-m01-introducao-ao-curso.md)

[O que é um terminal](../m01-introducao-ao-curso/as22-m01-a02-o-que-e-um-terminal.md) →

Material: <https://drive.google.com/file/d/150By-AOXCjjxADwz7vYTFq3OQxC7JBNc/view?usp=sharing>

## Transcrição

**[00:00]** Fala galera, tudo certo com vocês? Aqui é o Juliano e hoje nós vamos para mais um curso na Asimov Academy. Esse é o curso de Criando seu Setup para Programação Python. Nesse curso, nosso foco está em aprender a instalar o Python no nosso computador e configurar essa instalação. A gente também vai aprender a utilizar o terminal para navegar pelo computador e interagir com o Python através dele. Então, esse não é um curso técnico no sentido de que vocês vão aprender a fazer alguma coisa em Python, mas vocês vão entender todos os detalhes que estão por trás de uma instalação bem-sucedida de Python no computador de vocês. Então, o que motivou a gente a fazer esse curso aqui na Asimov Academy? Na realidade, existem muitas formas diferentes de instalar Python e isso é uma coisa boa, porque dá flexibilidade para a gente escolher a forma com que a gente quer instalar, mas por outro lado, quando a gente está começando a aprender a programar, isso pode ser um pouco confuso, porque a gente encontra muitos guias, muitas informações de como é que instala, utiliza o Anaconda, baixa por aqui e faz dessa forma, e a gente vai seguindo esse espaço sem necessariamente entender o que está acontecendo de fato, até para a gente tomar a decisão da forma que a gente acha mais interessante de instalar Python no nosso sistema.

**[01:14]** E às vezes a gente pode até encontrar informações conflitantes, então tem um site, um vídeo que fala para fazer de uma forma, outro que fala para fazer de outra e a gente não entende o que está acontecendo, não sabe se um deles está desatualizado, por exemplo, a gente acaba fazendo um monte de comandos e instalações sem entender o que está acontecendo de fato. E somado a isso, tem toda aquela estranheza inicial para quem não está acostumado a trabalhar com programação, de ter que interagir com o terminal, ter que mexer com linhas de comando, alguma outra coisa um pouco distinta daquilo que a gente está acostumado a fazer. Então, a gente começa a aprender algumas coisas sobre variáveis de ambiente, path, começam a surgir essas palavras e a gente não entende de fato o que é que elas são. Então, a ideia desse curso também é explicar um pouco isso, esclarecer essas ideias para vocês, principalmente para quem está tendo o primeiro contato com programação. E tem ainda uma infinidade de formas para rodar Python depois de estar instalado, então tem VSCode, tem PyCharm, tem outros programas, tem Jupyter Notebook, Google Colab...

**[02:08]** Muitas coisas que a gente acaba ouvindo por aí e se vocês não têm conhecimento antes pode acabar ficando um pouco confuso, tanto na parte de para que cada um desses programas serve, quanto como é que eu posso utilizá-los de forma efetiva. Tudo isso a gente vai abordar aqui também. E por mais que tudo isso que eu falei agora sejam questões que são tangenciais a Python, não é uma coisa da linguagem em si, vocês não vão montar um dashboard novo com isso, todos esses passos são muito importantes para a gente ter claro para conseguir utilizar Python de forma efetiva. E nas Immovie Academy a gente sente isso na pele, porque tem muitas dúvidas dos nossos alunos quando estão iniciando que são coisas simples de resolver, mas se a pessoa não tem o contato, não tem esse conhecimento de como está instalado, como está configurado, às vezes pode ser uma coisa muito difícil de resolver. Então, a ideia é entender um pouquinho como é que essa instalação funciona por debaixo dos panos, para que vocês possam instalar depois em qualquer lugar que vocês quiserem, sejam em um outro computador pessoal de vocês, seja de repente no computador da empresa, coisas assim, vocês conseguem fazer a partir desse curso sem ficar com nenhuma dúvida de como as coisas estão funcionando.

**[03:08]** Então, esse curso está estruturado em três grandes blocos. Começar falando um pouquinho sobre terminais, só para dar uma ideia para vocês do que eles são, de onde eles surgiram... Depois a gente vai passar para a instalação de Python e a gente vai fazer isso nos três principais sistemas operacionais, Windows, Mac e Linux, e depois eu vou mostrar para vocês como instalar e como rodar os principais programas que a gente utiliza para trabalhar com Python. E a gente está falando de VSCode, PyCharm, Jupyter Notebook e mais alguns outros que eu vou mostrar para vocês também. Então, por mais que não seja estritamente necessário vocês acompanhar 100% das aulas... Bom, se vocês sabem que vocês vão trabalhar no ambiente Windows, não necessariamente precisa acompanhar a instalação de Linux, às vezes pode ser interessante. Em primeiro lugar, para entender como é que funciona em outros sistemas operacionais... Em segundo lugar, porque pode ser que algum dia vocês tenham que fazer isso de fato.

**[03:56]** Por exemplo, mesmo o pessoal que trabalha muito com Windows eventualmente utiliza algum servidor, alguma coisa que está hospedada em um sistema Linux, e aí é legal saber os comandos, saber como é que usar a terminal, como é que fazer as coisas que a gente vai ver aqui no curso. E no passo de instalação de Python, eu vou utilizar máquinas virtuais. Isso significa que são computadores que estão setados como se eu tivesse aberto eles do zero, como se eu tivesse instalado o sistema operacional do zero hoje, sem nenhum programa instalado, sem nenhuma modificação feita... Então, a ideia é mostrar os passos que vocês precisam seguir para ter uma instalação de Python, considerando que o sistema operacional de vocês está zerado. É para não ter nenhum erro, nenhuma diferença de configuração no sistema de vocês. É claro que a gente não tem aqui como prever 100% dos casos que vão acontecer... Então, no futuro vão ser lançadas versões novas dos sistemas operacionais...

**[04:45]** Pode ser que vocês tenham alguma configuração específica no computador de vocês que vai fazer com que algum passo seja modificado, eu não tenho como prever tudo o que pode acontecer... Mas a ideia aqui é tentar fazer da forma mais geral possível para que vocês consigam seguir a maior parte dos passos e quando tiver qualquer tipo de problema, qualquer tipo de dúvida, vocês consigam entender e consigam procurar aquela dúvida específica que vocês podem ter. Então, beleza galera! Chega de conversa e vamos começar a aprender na próxima aula. Até lá!

---

[O que é um terminal](../m01-introducao-ao-curso/as22-m01-a02-o-que-e-um-terminal.md) →
