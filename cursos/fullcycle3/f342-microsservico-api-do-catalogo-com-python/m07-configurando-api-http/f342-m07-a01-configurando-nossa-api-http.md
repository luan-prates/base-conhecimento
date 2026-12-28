---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Configurando API HTTP"
aula: 1
titulo: "Configurando nossa API HTTP"
duracao: "05:35"
status: transcrita
conteudo_id: 14951
video_id: "18b73ab5-cda6-4846-a483-7b164ed375bf"
temas: []
---

# Configurando nossa API HTTP

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Configurando API HTTP](f342-m07-configurando-api-http.md)

← [Abstraindo listagem com generics](../m06-abstraindo-e-organizando/f342-m06-a04-abstraindo-listagem-com-generics.md) · [Executando o servidor HTTP com Docker](../m07-configurando-api-http/f342-m07-a02-executando-o-servidor-http-com-docker.md) →

## Transcrição

**[00:00]** Fala pessoal, a gente está agora finalmente entrando na parte da nossa API HTTP e dessa vez a gente vai utilizar o FastAPI. Lembrando, mais uma vez, não é um curso sobre FastAPI, você vai aprender um pouquinho. Eu escolhi ele porque eu acho ele muito simples e como a gente não vai utilizar um ORM, por exemplo, como o do Django, eu acho que vai ser muito mais simples a gente trabalhar com o FastAPI. Então a primeira coisa que a gente vai fazer aqui é, opa, deixa eu fechar isso aqui, é instalar o FastAPI e para isso a gente vai instalar ele com esse, entre colchetes e standards, tá bom? Que vai instalar algumas ferramentas a mais que vão ser úteis para a gente. Então a gente dá um pip no FastAPI, vamos verificar se ele realmente está instalado. Geralmente por ele estar instalado ele vai ter esse comando fastapi tá bom? Agora adicionado na sua CLI, na linha de comando e eu vou criar um novo arquivo aqui, o main.py por enquanto a gente vai chamar de main.py tem gente que chama de app.py, enfim fica ao seu critério deixa eu pegar ele aqui vamos criar ele em infra eu vou chamar uma pasta aqui de API.

**[01:06]** Uma outra pasta HTTP. Por quê? Porque futuramente a gente pode colocar também aqui uma outra API GraphQL, certo? Não só uma HTTP. Então HTTP no caso aqui, estou considerando uma REST, né? Então a gente vai agora criar um main aqui. E o legal do Fast API é que ele é muito, muito fácil de utilizar. Você só cria uma aplicação, ao contrário do Django, que tem aquele monte de manage.py, arquivos de configuração e tudo mais. Ele é muito mais parecido com o Flask, se você já utilizou. Onde você cria uma instância da sua aplicação. E aí você pode declarar uma rota simplesmente como, por exemplo, barra get, barra categories. Olha que bacana. Prontinho, já temos aqui nossa rota categories. E aí você define essa rota, basicamente, você diz qual método vai ser chamado através dessa rota.

**[02:00]** Eu vou ter aqui um método, por exemplo, list categories. E por enquanto eu vou só retornar um dicionário, categories. E aqui eu posso retornar uma lista, por exemplo, de category. E para mostrar para você o poder, digamos assim, do FastAPI e como ele já consegue lidar com objetos diretamente, especialmente se forem objetos do PyDantic, a gente vai criar aqui uma categoria de teste. Deixa eu até copiar aqui para não ficar digitando. Estou criando aqui uma categoria, tá bom? E eu tô só retornando essa categoria ali embaixo. Inclusive, vamos criar duas só pra, deixa eu importar as coisas que precisa, vamos criar aqui uma categoria com dois y, categoria e pronto. E aí eu vou colocar elas duas aqui, categoria y, y, perfeito. Então a gente tem aqui, definindo isso aqui tudo.

**[02:45]** Claro que não vai estar fazendo parte desse arquivo, tá? Eu estou aqui deixando aqui só de exemplo para a gente. O que importa é essa função aqui, onde isso aqui é equivalente ao URL do Django, né? O roteador. E você basicamente tem aqui o que seria a sua view do Django, que no fim das contas é a função que é chamada através dessa rota. E agora para executar. A gente vai usar esse comando bem grandão aqui. Fica tranquilo que depois a gente pode colocar isso no make e tudo mais. É o FastAPI. Dev. Só para executar o nosso código no modo desenvolvimento. Ou seja, ele vai ter um auto reload. E aí eu passo o caminho completo aqui. Do nosso main.py. Se você estivesse utilizando o FastAPI padrão. Se eu não me engano, e tiver um arquivo app.py na mesma página da qual você executou o comando, ele já encontraria automaticamente. Mas eu gosto de ser explícito, tá bom?

**[03:32]** E aí, basicamente, estou dizendo que no host 0000 na porta 8000, para expor para todo mundo na rede. Vamos dar um enter. E eu espero que ele rode. Ele até fala, olha só, encontrei, isso aqui eu acho muito bacana, tá? Ele mostra a estrutura de arquivos que ele encontrou, olha que bonitinho, até o que é o módulo Python, o que não é. Ele fala, olha só, esse aqui é o nosso app importável, tá bom? Em source, infra, api, tcp, main. E por fim, ele tem aqui a nossa rota 00008000 e 00008000 barra docs, que é a mesma coisa que acessar opa, pera aí, deixa eu botar no navegador aqui certinho vamos botar aqui no safari, a nossa rota 0000, ou local host 8000 também, funciona, tá? not found por quê? porque não existe essa rota realmente mas existe a rota categories olha que legal, e aqui tá meio feio. Deixa eu abrir no Chrome.

**[04:26]** Acho que vai ficar melhor. Peraí. Vou pegar o link aqui. Ah, perfeito. No Chrome eu tenho essa biblioteca de JSON instalada, que ele mostra parciado, bonitinho. Então você vê que ele já tá aqui, ó, renderizando direitinho, sem ter que botar ponto JSON, nada do tipo. Ele já apontar ponto de eis ou nada do tipo, ele já entende que é um objeto Pydantic e que esse objeto pode ser renderizado dessa maneira pro front-end. Então ele já renderiza, por exemplo, datetime no formato ISO, ele já renderiza um UUID como string, então ele já faz toda eu tô falando renderizar, mas o equivalente é serializar, tá bom? Então a gente já tem uma rota funcionando. E o legal é que ele falou dessa docs também. Você vir aqui, botar barra docs. Ele já mostra para você, olha, eu tenho aqui essa rota list categories. Não tem parâmetro, não tem resposta, não tem nada.

**[05:13]** Mais para frente, quando a gente começar a adicionar tipagem nessa nossa rota, você vai ver que interessante que fica essa documentação. E você pode inclusive até abrir aqui o JSON, OpenAPI JSON. Se você não conhece o OpenAPI, é só uma especificação aberta de APIs, tá bem? E com isso a gente configurou o nosso FastAPI e a nossa rota aqui de... Opa, deixa eu voltar para o nosso código.

---

← [Abstraindo listagem com generics](../m06-abstraindo-e-organizando/f342-m06-a04-abstraindo-listagem-com-generics.md) · [Executando o servidor HTTP com Docker](../m07-configurando-api-http/f342-m07-a02-executando-o-servidor-http-com-docker.md) →
