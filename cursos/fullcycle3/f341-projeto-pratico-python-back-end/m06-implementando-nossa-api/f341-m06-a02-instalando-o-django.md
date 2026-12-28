---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Implementando nossa API"
aula: 2
titulo: "Instalando o Django"
duracao: "05:07"
status: transcrita
conteudo_id: 12353
video_id: "9c4fd024-65de-4048-a69e-02f43c508997"
temas: []
---

# Instalando o Django

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Implementando nossa API](f341-m06-implementando-nossa-api.md)

← [Arquitetura do Django](../m06-implementando-nossa-api/f341-m06-a01-arquitetura-do-django.md) · [Criando nosso projeto Django](../m06-implementando-nossa-api/f341-m06-a03-criando-nosso-projeto-django.md) →

## Transcrição

**[00:00]** E aí pessoal, bem-vindos a nossa segunda aula, onde a gente vai aprender, ou melhor, vai instalar o nosso Django, finalmente. Então aqui eu tô no site da documentação do Django, se você jogar Django, Python, no Google, qualquer coisa assim, você vai cair aqui nessa documentação, e ela tem tanto em português quanto em inglês, o que é muito bom. Então aqui eu coloquei ela em português, e eu recomendo muito que você faça o tutorial. Então vem aqui e faz todos esses passos, tá bom? Você vai levar aí, da última vez que eu fiz, eu lembro que eu levei umas duas horas mais ou menos, talvez três horas pra fazer, mas é muito legal, porque em duas a três horas você pega uma visão bem ampla do Django, você consegue ver todas as partes dele, então vai ficar tudo muito mais fácil de quando a gente estiver fazendo aqui o nosso projeto. Lembrando que, apesar de a gente estar utilizando Django, lembra, framework is a detail, a nossa framework é um detalhe, como o Uncle Bob diz.

**[00:51]** Então a nossa preocupação não é se preocupar com todos os detalhes do Django, ficar aprofundando muito nele, a gente está utilizando ele como uma ferramenta para conseguir construir nossas APIs. Mas a ideia não é você virar um especialista em otimização do Django e tudo isso, tá bom? Então por isso que é legal, inclusive, você complementar. Se você se interessa por essa parte, você realmente vir aqui e dá uma lida nesse tutorial fazer, é um tutorial bem prático, tá bom, é bem mona massa, realmente o legal é você ir vendo cada parte e fazendo você mesmo. Então super recomendo, fica aí a dica, inclusive recomendo começar por ele, ao invés de começar tentando ler toda a documentação. Então sem mais delongas, para a gente instalar o Django, nem sei se tem aqui a parte de instalação, não acredito que tenha, deixa eu clicar aqui, instalando Python, instalando Django, instalar a versão oficial, aí ele já leva aqui para a gente, utilizando o pip install django.

**[01:40]** Então eu vou copiar isso aqui, vamos para o nosso VS Code, vamos verificar que o nosso ambiente virtual está ativado, beleza? Então a via info está aqui, e vou dar aqui o python mpip install django. E no meu caso, eu já tinha ele aqui instalado, mas para você, você tem que receber uma resposta, afinal de contas é que o Django foi instalado, e caso você já tenha ele instalado por algum motivo no seu ambiente virtual, só verifica que ele está na versão 5.0, tá bom, pelo menos na 5.0, se eu der por exemplo um pip freeze, aqui é um comando do pip que ele mostra todos os pacotes instalados, olha só, eu vou ver que eu tenho o Django aqui igual a 5.0.1, se eu for o 5.0 já está bom, só para a gente garantir que vai ter menos inconsistências entre o que eu estou fazendo, e o que você está fazendo aí do seu lado, tranquilo?

**[02:27]** E uma coisa que faltou eu falar aqui na documentação, é que apesar de eu recomendar sim você fazer o tutorial primeiro, depois você pode voltar aqui, e se você rolar a tela um pouquinho para baixo, você vai ver que ele explica como a documentação está organizada, porque a documentação do Django é muito, muito extensa, e aqui mais para baixo é legal que ele tem partes específicas do Django, por exemplo, olha, a camada de modelo, não sei nem porque está em inglês aqui agora, deixa eu voltar para português, vamos descer aqui de novo, a camada de modelo, traduzir certo, o Django fornece uma camada de abstração, então você pode olhar aqui, poxa, não estou entendendo muito bem esse negócio de Query Set, ou por exemplo, eu mesmo, o Gabriel falou aqui na aula, passou pela migração, mas não entendi exatamente o que é migração, ou como ela funciona, então você vem aqui, você pode pesquisar por cada tópico, é bem legal, mais uma vez, tem muita, muita coisa, vai ter os Query Sets, como que eu faço consulta no Django, porque assim, a gente não vai ficar focado em fazer consulta super, super complicada, nem nada assim, mas caso você queira adicionar alguma coisa no seu projeto, queira fazer um negócio diferente, é claro que você pode, e aí tem a camada de visão, a nossa view, como que funciona, ah, como que as configurações de URL são feitas, como que eu posso fazer uma view de uma maneira diferente, a camada de template, que apesar da gente não estar utilizando no nosso projeto, tem muitos projetos que gostam de utilizar o Django, justamente porque ele tem uma facilidade em escrever um template de HTML, já vem embutido ali uma engine para renderizar o template, formularios também, que é uma parte muito forte do Django, é muito fácil você fazer uma aplicação web que tenha formularios para você conseguir criar modelos, interagir com eles, fazer updates, coisas assim, enfim, você vai rolando aqui, tem muita, muita coisa, até parte de segurança, internacionalização, a gente não vai passar

**[04:08]** em tudo isso, com certeza, eu só queria deixar claro para você, eu acho que vale a pena você favoritar essa URL aí, o Django Documentation, a parte de documentação, para você voltar nela quando precisar. Então a última coisa que faltou a gente verificar é que o nosso Django realmente está instalado, então vou por exemplo abrir um terminal qualquer e vou dar um import Django, e é para você obter que esse Django existe, no caso é para você não ter resposta nenhuma aqui, porque se eu der por exemplo import flask, ele vai falar, olha, modus not found, então só isso para você garantir que o seu Django for instalado, a gente entendeu um pouquinho sobre a documentação dele, e de dever de casa, eu sei que é um pouco longo, mas eu recomendo você pelo menos começar a fazer o tutorial, ele é bem dividido em várias partes, cada parte tem um começo e um fim muito bem definido, então pode pegar e fazer um por dia aí, super recomendo, você vai gastar 20 minutinhos aí por dia e vai entender muito mais como o Django funciona e isso vai ajudar você, não só aqui no curso, mas na sua vida profissional também.

---

← [Arquitetura do Django](../m06-implementando-nossa-api/f341-m06-a01-arquitetura-do-django.md) · [Criando nosso projeto Django](../m06-implementando-nossa-api/f341-m06-a03-criando-nosso-projeto-django.md) →
