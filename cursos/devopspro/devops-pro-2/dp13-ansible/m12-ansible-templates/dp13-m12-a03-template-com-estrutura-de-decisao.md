---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Templates"
aula: 3
titulo: "Template com estrutura de decisão"
duracao: "04:41"
status: transcrita
conteudo_id: 342
video_id: "6ab491f5-8a8d-45b5-8e01-53bbb3940484"
temas: []
---

# Template com estrutura de decisão

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Templates](dp13-m12-ansible-templates.md)

← [Template Simples](../m12-ansible-templates/dp13-m12-a02-template-simples.md) · [Template com estrutura de repetição](../m12-ansible-templates/dp13-m12-a04-template-com-estrutura-de-repeticao.md) →

## Transcrição

**[00:00]** Maneiro, mas o template não faz só isso. Você vai colocar ali um valor e ele vai trocar. Você consegue utilizar a estrutura de decisão e repetição também. Então, vamos começar trabalhando com a estrutura de decisão. Eu vou voltar aqui para o meu VS Code e agora eu quero fazer o seguinte. Eu quero fazer com que esse template consiga gerar essa mensagem no arquivo utilizando idiomas, colocando aqui em português ou em inglês. Então, eu vou ter que trabalhar com uma estrutura de decisão. Primeiro, colocando aqui na variável também o idioma. Eu vou trabalhar só com o PT-BR e outros. Não vou fazer aqui de uma forma tão complexa assim, mas eu vou colocar aqui PT-BR, certo?

**[00:48]** E agora eu vou voltar para o template e vou colocar a estrutura de decisão, onde eu vou inserir aqui, dizendo, olha, caso esse cara, caso o valor aqui da variável seja PT-BR, ele vai lá e coloca aqui a mensagemagem olá né fulano tudo bem com você no caso se for outro vou botar em inglês no caso aqui botar aqui hi fulano usuário how are you beleza e como eu vou trabalhar agora com uma estrutura de decisão eu não vou utilizar duas chaves eu vou colocar aqui uma chave só e vou definir aqui o percentual porque eu vou estar trabalhando com comando com uma uma estrutura de decisão e aí cara mesma coisa que linguagem de programação vou colocar aqui if, no caso eu vou trabalhar com a variável aqui idioma, certo?

**[01:46]** E aí eu vou verificar, se esse idioma, se o idioma especificado aqui for ptbr, ele vai fazer o que? Ele vai entrar como verdadeiro aqui, no caso eu vou fechar aqui, porque eu terminei a instrução if. E caso isso aqui seja verdadeiro, ele vai executar esse carinha, pegando o valor do usuário, beleza? E caso não seja, aí eu vou colocar aqui um else, certo? Deixa eu colocar aqui um else também aqui. E eu vou colocar, vou botar aqui, e eu vou colocar hello, vou botar aqui hi, vai ser informal a parada, botar aqui hi, usuário, né, e aí eu boto how are you, certo?

**[02:38]** Beleza? Dessa forma aqui, né, então depois eu também tenho que fechar aqui a estrutura de decisão botar aqui um end if certo e aí tá pronto agora ele toma decisão aqui ah faltou um percento aqui ele toma a decisão aqui baseado no parâmetro idioma então eu começo a colocar uma inteligência na geração do meu template. Tá vendo como é que é importante saber lógica de programação, não ser um desenvolvedor e tal, mas saber essa lógica de programação, if, else, é importantíssimo, porque aí você vai conseguir ter muito mais facilidade na hora de montar esses templates. Aí, aí beleza fiz aqui vamos executar esse cara deixa eu voltar aqui para o meu terminal certo botar aqui e aí eu vou executar esse cara extravar vamos ver o que que vai gerar executou aqui beleza Vejo aqui o exemplo. Olá, Fabrício. Tudo bem com você?

**[03:45]** E aí, vamos ver o que vai acontecer se eu mudar essa variável. Vou botar aqui, ó. É N traço US. Vamos ver o que vai acontecer. Ou qualquer outro valor que eu fosse colocar aqui, né? Porque o inglês seria o default, padrão, né? Passei aqui, beleza. Vamos ver aqui. Show, vamos ver aqui, show de bola. Hi Fabrício, how are you? Então agora ele está com essa inteligência também para trabalhar com vários idiomas. Ah Fabrício, o que eu vou fazer com isso aqui? Você pode colocar no seu parâmetro de configuração, no seu arquivo de configuração, campos que não são obrigatórios, ou que precisa ter uma combinação de valores para setar, você pode colocar essa estrutura aqui de decisão. A ideia é você pegar aqui a sintaxe, como é que ela funciona.

---

← [Template Simples](../m12-ansible-templates/dp13-m12-a02-template-simples.md) · [Template com estrutura de repetição](../m12-ansible-templates/dp13-m12-a04-template-com-estrutura-de-repeticao.md) →
