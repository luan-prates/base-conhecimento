---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Templates"
aula: 4
titulo: "Template com estrutura de repetição"
duracao: "03:38"
status: transcrita
conteudo_id: 343
video_id: "2c3052f2-7f10-4f71-bf8d-758de7275eeb"
temas: []
---

# Template com estrutura de repetição

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Templates](dp13-m12-ansible-templates.md)

← [Template com estrutura de decisão](../m12-ansible-templates/dp13-m12-a03-template-com-estrutura-de-decisao.md) · [Aprimorando a configuração do NGINX](../m12-ansible-templates/dp13-m12-a05-aprimorando-a-configuracao-do-nginx.md) →

## Transcrição

**[00:00]** E para complementar a criação de templates, eu tenho também estrutura de repetição. Eu posso determinar aqui um for para trabalhar junto com o meu template aqui para gerar o meu arquivo final. Então, vamos mudar aqui de novo o nosso arquivo de variável e vamos colocar aqui usuários. Agora, eu quero ter vários usuários. usuários agora eu quero ter vários usuários vou botar aqui Fabrício vou botar aqui fulano vou botar aqui José vou colocar também aqui Maria e tá bom aqui quatro já tá legal o idioma que eu vou manter e agora eu vou acrescentar aqui no meu template a estrutura de repetição para que ele pegue todos os usuários e faça ali, olá, ou então hi, how are you, como vai você, tudo bem com você então aqui eu vou adicionar aqui em cima um outro aqui, o carácter de template certo, outra chave aqui de template e vou especificar aqui no caso o for.

**[01:07]** O for aí vai ter a estrutura onde eu vou primeiro colocar qual vai ser a variável do item que eu estou trabalhando naquele momento e aqui eu vou utilizar o win e vou especificar o usuário. Lembrando que o for, o que ele faz? Qual é a função do for? É pegar uma lista, varrer todos os itens dessa lista, colocar numa variável aqui, passo a passo, um a um, onde eu tenho um bloco de execução do que eu vou fazer com cada item da lista. Então, ele vai pegar uma lista, vai pegar o primeiro item, vai executar as instruções que estão logo abaixo. Vai, no final, pular para o próximo item da lista e vai executar até essa lista terminar.

**[01:56]** Então, aqui eu determinei que eu vou varrer a lista de usuários, que foi especificada aqui nas variáveis. a lista de usuários, que foi especificada aqui nas variáveis. Vou colocar aqui a variável usuário como item corrente que eu estou utilizando nesse momento. Ele vai aqui fazer o print, vai imprimir aqui a mensagem de boas-vindas. E no final da instrução do for, eu tenho que também colocar o end for, para falar, olha, esse bloco aí essa execução acabou, você vai executar aqui e o legal é que, olha só, eu tenho uma estrutura de repetição junto com uma de decisão, porque ele vai ver também se é ptbr e vai fazer ali a troca de idioma caso precise então dessa forma aqui, o que eu vou fazer?

**[02:48]** Vou voltar aqui, vou dar um clear, executo aqui o extravars, passando aqui o extravars, ele vai imprimir aqui, vamos ver o que vai acontecer. Exemplo, vou testar, a mesma coisa. Hi Fabrício, how are you? Hi fulano, hi José e hi Maria. Se eu mudar aqui, colocar, deixa eu voltar aqui pro meu VS Code, colocar aqui o PT, cadê? PT-BR e salvar aqui, ele vai fazer a mesma coisa, só que agora com português. Vamos ver aqui, foi, ok, vamos lá, deixa eu ver aqui, playbook, exemplo, só que agora ele está em português, mas ele pegou todos os valores e varreu ali exatamente como eu queria.

---

← [Template com estrutura de decisão](../m12-ansible-templates/dp13-m12-a03-template-com-estrutura-de-decisao.md) · [Aprimorando a configuração do NGINX](../m12-ansible-templates/dp13-m12-a05-aprimorando-a-configuracao-do-nginx.md) →
