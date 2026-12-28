---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Construindo dashboards com Dash"
aula: 6
titulo: "Layout 2"
duracao: "07:48"
status: transcrita
conteudo_id: 1902
video_id: "78092001-256e-46d5-b3a7-6c614865bb46"
temas: []
---

# Layout 2

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Construindo dashboards com Dash](da29-m02-construindo-dashboards-com-dash.md)

← [Customização do layout](../m02-construindo-dashboards-com-dash/da29-m02-a05-customizacao-do-layout.md) · [Decorators](../m02-construindo-dashboards-com-dash/da29-m02-a07-decorators.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Agora, na sala, eu vou mostrar para vocês alguns outros componentes do Dash, para vocês pegarem só um pouco mais de experiência com HTML e com os DCC, com os Dash Core Components. Então, aqui eu tenho uma estrutura padrão, que eu acho que vocês sempre deveriam sair dela para criar os projetos Dash de vocês, que é aquilo que eu comentei no tablet, que é os imports, instanciar o Dash, aqui deixar já pré-definido o Dash.layout e aqui embaixo deixar o servidor rodando. A gente vai aprender daqui a pouquinho também a como dar vida, como dar funcionalidade para o nosso código, que seriam os callbacks. Então, eles estariam disponíveis nessa zona aqui, nessa região aqui, mas não é o caso dessa aula. Vou só criar um dashboard um pouquinho mais complexo nela. Então, aqui eu vou mostrar para vocês alguns outros seletores de formulário que vocês já devem ter visto por aí.

**[00:50]** Vamos começar dando um label, dando um nome para ele. Então, eu vou usar o HTML label, que vai ser só uma tagzinha que vai acompanhar um dos nossos seletores. Vamos colocar aqui drop-down. Vou dar uma vírgula, porque aqui eu já passei de cara isso aqui dentro do children. O primeiro atributo dentro do div é a children. Então, ou a gente pode escrever children ou simplesmente sair colocando essa lista aqui que já funciona também. E agora eu vou criar, como a gente escreveu aqui drop-down, eu vou acessar o drop-down. Drop-down seria aquela caixinha que a gente clica, seleciona e pode ver várias opções. Então, eu vou dar um ID para ele, eu vou chamar de drop-down, dp1, seria o título dele. Isso aqui é uma prática bem importante, a gente sempre dá IDs para os nossos elementos, como eu comentei anteriormente.

**[01:41]** E aqui eu vou passar opções. Então, essas opções para o drop-down do Dash, ela tem uma cara específica que ele pede. Ele nos pede uma lista contendo cada elemento da lista e cada elemento da lista é um dicionário. Nesse dicionário, obrigatoriamente, a gente tem que ter a chave label e a chave value. Label é o que vai aparecer para a pessoa e value vai ser o valor interno que esse drop-down vai assumir quando no futuro a gente começar a interagir e dar vida para ele. Então, eu vou colocar aqui um label, vamos chamar aqui e fazer estados, por exemplo, a de Rio Grande do Sul. Vamos botar o value dele como sendo RS. A chave do dicionário. Então, todos os elementos têm que ter essa cara.

**[02:29]** Label e value. Aqui eu errei. Agora sim. Eu vou copiar isso aqui e vamos colocar três opções. Dá uma vírgula, vou colar, vou dar outra vírgula e colar e vou só substituir. Vamos colocar aqui São Paulo, SP. Vamos colocar aqui, sei lá, Paraná. E aqui é importante que a gente diga para ele qual é o valor que a gente quer para o padrão que já vem definido. Então, vamos colocar RS. Eu vou executar esse meu código, esse meu projeto, ver se tem algum problema. A gente vai vendo aos pouquinhos cada componente que eu for criando. Aqui eu errei, é options e não option. Então, eu vou rodar, salvar. Ele me disse aqui que não existia. Agora deu certo. Se eu vim na minha tela, ele está com o componente antigo. E aqui a gente já tem um drop-down feito com esses três estados. Reparem que a gente já automaticamente veio com o padrão valor RS.

**[03:17]** Então, caso vocês queiram fazer mais coisas, vocês acessem aqui Dash Core Components, venham no drop-down, não no download, desculpa, aqui no drop-down, vai ter uma série de outras opções e alguns outros exemplos que vocês podem ir fazendo. A gente também tem a opção de criar esses checklists aqui. Então, esse checklists, ele pede a mesma lógica que o drop-down. Eu vou vir aqui, vou copiar isso aqui, vou dar uma vírgula só, vou colar, vou trocar para o checklist e vou trocar aqui para o checklist. Checklist. E aqui eu vou trocar por CL1. Eu vou deixar marcado do mesmo jeito. Vou salvar, vim aqui no meu projeto, atualizar. E aqui a única diferença é que como a checklist permite que a gente selecione vários valores, o value tem que ser uma lista.

**[04:06]** Então, eu vou salvar, vou rodar de novo e a gente já tem agora um drop-down e um checklist aqui embaixo. Um detalhezinho de estilos que eu gosto de fazer, eu acho que está muito colado os dois aqui. Eu poderia fazer com que essa label aqui ficasse com uma certa distância em relação ao Rio Grande do Sul aqui em cima, por exemplo. Como é que eu poderia fazer isso? Eu viria aqui no label, passaria style, como eu mostrei para vocês anteriormente, e eu quero que ele tenha um margem top de 25 pixels, por exemplo. Eu vou salvar, rodar de novo. Aqui uma coisa que a gente pode fazer, eu poderia simplesmente vir aqui e afastar um pouquinho esses componentes, acho que eles estão muito perto uns dos outros. Então, eu poderia vir simplesmente nesse meu drop-down menu, aqui em cima, por exemplo. Vou colocar aqui um style e eu vou dar que eu quero um margem na parte de baixo de uns 50 pixels, por exemplo.

**[04:57]** A gente dá uma separadinha nos nossos valores. Então, eu salvei, vou dar uma atualizadinha e reparem que a gente ficou com um afastamento agora entre a caixinha de cima e esse valor aqui de baixo. Acho que 50 ficou demais, vou botar uns 25 e eu vou copiar isso aqui também para o nosso checklist. Próximos componentes. Eu vou vir aqui, copiei de novo o nosso label e eu adicionei agora o DCC Input. O DCC Input é uma caixinha de tempo de texto bem simples que a gente vai digitar textos aqui dentro. Então, eu vou colocar já um valor pré-definido, que eu coloquei SP e era do tipo text. Teriam outros tipos aqui, como e-mail, password, mas o text é o mais padrão que permite que a gente digite texto-texto normalmente. Então, eu vou atualizar. Tá lá, a gente tem uma caixinha de texto que eu poderia simplesmente digitar textos aqui.

**[05:42]** Depois eu vou ensinar a vocês como é que a gente faz para pegar esses valores, manipular eles e fazer coisas úteis com eles. Mas nesse momento eu preciso mostrar como construir, claro. E aí, por último, eu coloquei aqui um slider, coloquei um label de slider e eu vou adicionar um slider, que seria um elemento onde a gente arrasta e seleciona valores. Então, o slider eu vou salvar, vou mostrar para vocês o resultado final e depois eu vou explicar a causa caso para ficar mais claro. Então, eu tenho aqui que esse slider, ele nada mais é do que uma barra horizontal onde eu posso ir selecionando e ele vai me dizer os valores que ele tem. Então, o que a gente tem? Eu posso dizer o mínimo para ele, qual o valor mínimo, qual o valor máximo, quais são as marcações que ele vai ter. Então, aqui é importante que ele tenha um dicionário contendo o valor e aqui, nesse caso, se eu executar esse dicionário e mostrar para vocês o resultado dele aqui no nosso menu, o que ele fez?

**[06:31]** Ele colocou 1 e aí label 1, depois ele colocou 2, 2, 3, 3, ou seja, o valor associado e a label desse cara. E reparem que só o valor 1 aqui, ele está com esse label 1, depois 2, 3, 4 e assim por diante. Então, só para mostrar que dá para a gente fazer essas customizações diferentes. O primeiro valor eu quero de um jeito, o segundo de outro. Eu poderia simplesmente tirar esse label aqui e todo mundo ficar com o mesmo valor. E reparem que ele não veio até aqui, nesse 0, não tem nada ali em cima, porque o mínimo está 0, mas ele começou em 1. E o value seria o valor original dele. Então, esses são alguns exemplos de layouts e de componentes que a gente pode utilizar no nosso projeto. Vocês vão ver que na documentação tem uma série de outras combinações e outras coisas, mas a essência de uso delas é muito parecida com isso.

**[07:16]** Vocês vão ver na documentação quais são os componentes mais básicos, se vocês querem, por exemplo, uma outra coisa, por exemplo, um drop-down menu ou um input mais complexo com texto. Mas, em essência, basta apenas a gente trabalhar com os parâmetros diferentes aqui, que a coisa vai funcionar e se encaixa dentro do layout utilizando esse elemento aqui, app.layout. Espero que tenham entendido essa parte de layout. Na próxima parte, a gente vai falar sobre como dar vida a esses nossos projetos. Então, bora lá.

---

← [Customização do layout](../m02-construindo-dashboards-com-dash/da29-m02-a05-customizacao-do-layout.md) · [Decorators](../m02-construindo-dashboards-com-dash/da29-m02-a07-decorators.md) →
