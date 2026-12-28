---
tipo: aula
curso: "Analista de Dados"
disciplina: "ETL básico: acessando API de aeroporto com Python e Postman (projeto)"
modulo: "ETL Python"
aula: 2
titulo: "Primeiro GET usando Python"
duracao: "04:31"
status: transcrita
conteudo_id: 63792
video_id: "2d491f1e-ff67-4427-b2fc-c5beae4d3104"
temas: []
---

# Primeiro GET usando Python

[Analista de Dados](../../00-analista-de-dados.md) › [ETL básico: acessando API de aeroporto com Python e Postman (projeto)](../da17-etl-basico-acessando-api-de-aeroporto-com.md) › [ETL Python](da17-m03-etl-python.md)

← [Criação do Projeto e Leitura das Variáveis de Ambientes](../m03-etl-python/da17-m03-a01-criacao-do-projeto-e-leitura-das-variaveis-de.md) · [Paginação – Extraindo Número de Páginas](../m03-etl-python/da17-m03-a03-paginacao-extraindo-numero-de-paginas.md) →

Material: <https://drive.google.com/file/d/1vdcCv42q-pzq2yWdyehLqfu3ljxE0VYt/view?usp=sharing>

## Transcrição

**[00:00]** Olá, bem-vindos novamente ao nosso curso de ETL. E na última aula nós tínhamos carregado as variáveis de ambiente, né? Chegamos até esse ponto e agora vamos fazer a primeira chamada ao Endpoint Flights, tá? Para isso nós vamos gerar uma URL e essa URL, ela vai depender de uma constante. Você lembra bem que no método getFlights, esse BaseURL, ele aparece, ele é uma constante. Ele está em todos os lugares, tá? Então em vez de eu colocar aqui, eu posso criar um arquivo constantes.py e colocar aqui o BaseURL, tá?

**[00:45]** Entre aspas que vai ser uma literal string e vou copiar esse valor aqui do postman, tá? Eu vou preferir colocar a barra porque eu quero que os endpoints sejam chamados somente com o nome deles, sem a barra. Então salvei e aqui em extrair eu vou chamar BaseURL mais o Endpoint. Então toda a URL vai ser a URL base mais o Endpoint, por exemplo, aquele da HTTP e o Endpoint Flights, que é um dos parâmetros da rotina da função getEndpoint. Então eu vou pedir para o VSCode carregar isso aqui para mim, só que o VSCode está fazendo uma coisinha estranha que é colocar esse nome completo, não precisa, porque constante está no mesmo diretório, na mesma pasta que extrair.

**[01:38]** Então a partir desse momento, eu executando, eu devo ter a URL completa, tá? Então para testar vamos executar e ver aqui quanto que está dando a URL. Então está a URL aqui completa com o Flights, eu vou apertar CTRL D para sair do debugger, está entrando na linha 15, logo abaixo. Só que em alguns casos o Endpoint é seguido de um código, então se existir o código Endpoint ID, eu vou anexá-lo também a URL, URL é igual a URL mais uma barra, né? Precisa de uma barra para separar, olha aqui, o Endpoint, barra e o código, né? Então vai mais, para juntar a outra literal que é o Endpoint ID, outra literal string.

**[02:26]** Ok, então se fosse o Flights com ID, eu também teria o ID e a URL, ok? Então vamos utilizar a biblioteca Requests para fazer a nossa requição com o método Get. Para isso, eu vou fazer resultado, underline Get, criar essa variável e chamar Request.Get, só que esse modo Request não está sendo carregado, então vou pedir para o VS Code adicionar isso aqui para mim no começo, olha, e é o método Get, o método Get precisa de uma URL, que é a nossa URL, precisa do headers, que é o cabeçalho que a gente já tem e precisa dos parâmetros, que por enquanto é não, a gente não tem nenhum Endpoint chamando parâmetros, então a gente nem falou ainda sobre os parâmetros possíveis, a gente vai falar lá na frente, então com isso nós podemos fazer a chamada e vamos verificar com o Debugger qual o resultado retornado aqui, vamos executar de novo, usando o .env.

**[03:30]** Ok, vamos ver a URL primeiro, está a URL do Flight, e vamos ver o resultado. Eu começo a escrever, aperto o Tab e ele completa, deu 200, o código 200 significa que foi retornado ok, então fizemos a nossa primeira chamada, então vamos ter o resultado Get. Aperto o Tab para ver todas as propriedades e tenho aqui um tal do JSON, então vou chamar esse método JSON e aqui eu tenho todos os dados da primeira página do Flight, essa aqui é a primeira página, nós não fizemos nenhum código ainda para fazer a parte de paginação. Então na próxima aula nós vamos concluir essa função e vamos fazer todo o esquema de paginação e também, muito importante, respeitar o tempo mínimo entre as chamadas da API do aeroporto de Skipool, que a gente viu lá atrás que existe um limite na nossa conta free, a gente vai ter que respeitar isso, então até a próxima aula.

---

← [Criação do Projeto e Leitura das Variáveis de Ambientes](../m03-etl-python/da17-m03-a01-criacao-do-projeto-e-leitura-das-variaveis-de.md) · [Paginação – Extraindo Número de Páginas](../m03-etl-python/da17-m03-a03-paginacao-extraindo-numero-de-paginas.md) →
