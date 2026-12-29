---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Cert-Manager e Let’s Encrypt"
aula: 4
titulo: "Criando os Issuers de Homologação e Produção"
duracao: "07:39"
status: transcrita
conteudo_id: 205
video_id: "35dfc29f-0f3e-46ee-acb5-1012ee435a62"
temas: []
---

# Criando os Issuers de Homologação e Produção

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Cert-Manager e Let’s Encrypt](dp15-m27-cert-manager-e-lets-encrypt.md)

← [Iniciando a Aplicação de Exemplo](../m27-cert-manager-e-lets-encrypt/dp15-m27-a03-iniciando-a-aplicacao-de-exemplo.md) · [Criando o Certificado e Configurando as Rotas](../m27-cert-manager-e-lets-encrypt/dp15-m27-a05-criando-o-certificado-e-configurando-as-rotas.md) →

## Transcrição

**[00:00]** Então agora eu vou criar o meu issue. O meu issue é a minha autoridade certificadora. No caso aqui, eu vou utilizar o Lexing Crypt. Eu vou criar dois issues. Eu vou criar um issue de homologue, onde eu vou fazer os meus testes para ver se ele vai pegar o certificado. Só que quando eu for utilizar, ele vai falar que não é um certificado válido. Porque realmente é um ambiente de homologação e ele não gera esse certificado válido porque realmente um ambiente de homologação e ele não gera esse certificado válido ele simplesmente me entrega um certificado para ver se tá tudo ok se tá indo lá no na na certificadora então é só para teste porque se eu utilizar a produção e falhar muitas vezes por questão de configuração algo assim ele pode acabar bloqueando a minha solicitação então é sempre legal primeiro testar em homologação e depois ir para produção então vou criar os dois issues aqui eu vou criar como cluster issue que eu posso utilizar em todos os namespaces do meu cluster Kubernetes e para fazer com isso eu posso simplesmente botar aqui o namespace e funcionaria numa boa.

**[01:12]** Então vamos lá, primeiro eu vou criar prazo homolog ponto yaml e agora eu vou criar o meu manifesto desse ish mesma coisa que a gente faz em todos os manifestos api version set manager ponto io barra v1 kind cluster issue metadata, vou colocar aqui o name let's encrypt traço homolog spec vou colocar aqui o namespace também pra ele ficar lá junto com o set manager set manager ok spec agora ok spec agora aqui eu vou especificar qual modo que eu vou utilizar para me comunicar com o certificador, eu vou utilizar um acme que é o que eu uso no Let's Encrypt vou botar aqui o server tem que botar lá o endereço de comunicação com a certificadora. .let encrypt

**[03:05]** .org barra da Eletro e-mail, aí eu vou colocar o meu e-mail de cadastro fabricioverones arroba vou botar aqui verones.dev vou colocar aqui aonde eu vou armazenar o secret que vai armazenar os dados de chave privada do meu certificador Acme private key secret ref copy o name let's encrypt opa homolog, opa, homolog.

**[04:09]** Então, todos os dados da minha certificadora e do meu endereçamento, minha chave do Acme, vai estar dentro desse secret, ele vai utilizar esse secret para armazenar. utilizar esse secret para armazenar aqui ele vai perguntar eu vou configurar como ele vai resolver essa verificação para certificar no caso eu vou colocar o inglês caso eu quisesse utilizar um outro índice para isso por exemplo se eu tivesse o índice eo tráfico instalados ao mesmo tempo eu posso fazer eu colocaria o inglês classe por exemplo do indynex ao invés do tráfico no caso aqui a gente vai utilizar realmente o traffic certo agora eu vou aplicar esse cara kubectl apply zephyr issure homolog criou vamos dar uma olhada aqui, kubectl get cluster-issue-nzen-cert-manager Está aqui, já está criado.

**[05:38]** Agora, eu vou criar o de produção também. Então, eu vou aproveitar aqui esse carinha que eu copiei vou botar aqui vou renomear botar aqui nele prod e pra trabalhar com isso de produção eu só vou remover esse cara aqui, esse endereço e vou mudar aqui de homolog pra prod prod que aí eu tô trabalhando com o endereço de produção mudar aqui também o secret que eu vou ter que ter um secret de produção deixa eu só acertar aqui o nome dos arquivos colocar o issue aqui eu não coloquei o R e agora eu vou aplicar esse cara também vou botar aqui, opa, prod, aplico foi, deixa eu verificar agora ué, não tá com namespace aqui não apliquei, ah eu apliquei o de produção deixa eu ver o que está errado aqui o name está homolog, ah não salvei o arquivo deixa eu clicar hoje homolog pra conferir se está tudo certo faz certo que dá certo

**[07:25]** agora ele vai criar criou agora vamos instalar está lá os dois, perfeito então agora eu já tenho os meus issues criados agora estou com os issues criados vou partir para a criação do certificado

---

← [Iniciando a Aplicação de Exemplo](../m27-cert-manager-e-lets-encrypt/dp15-m27-a03-iniciando-a-aplicacao-de-exemplo.md) · [Criando o Certificado e Configurando as Rotas](../m27-cert-manager-e-lets-encrypt/dp15-m27-a05-criando-o-certificado-e-configurando-as-rotas.md) →
