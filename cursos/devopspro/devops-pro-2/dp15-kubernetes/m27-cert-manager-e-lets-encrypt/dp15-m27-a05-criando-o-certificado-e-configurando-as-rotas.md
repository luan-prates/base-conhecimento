---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Cert-Manager e Let’s Encrypt"
aula: 5
titulo: "Criando o Certificado e Configurando as Rotas"
duracao: "11:25"
status: transcrita
conteudo_id: 206
video_id: "8f9e9db4-cefc-43c0-9290-a4984ad2d1ff"
temas: []
---

# Criando o Certificado e Configurando as Rotas

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Cert-Manager e Let’s Encrypt](dp15-m27-cert-manager-e-lets-encrypt.md)

← [Criando os Issuers de Homologação e Produção](../m27-cert-manager-e-lets-encrypt/dp15-m27-a04-criando-os-issuers-de-homologacao-e-producao.md)

## Transcrição

**[00:00]** Agora eu tenho que criar o objeto certificado que vai interagir com o meu cluster issue e obter o certificado TLS lá com a minha certificadora. E aí depois que eu tiver esse objeto certificado criando o secret tudo direitinho lá no meu cluster, eu posso configurar o ingress route utilizando essa chave tls então eu vou criar aqui o meu certificado.eml e vou criar agora o eml o objeto manifesto do certificado que é o certificate mesma coisa Mesma coisa, API version certmanager.io barra v1. metadata name let encrypt prazo veronês prazo net prazo set beleza posso colocar aqui o namespace no caso não vou colocar colocar aqui o namespace, no caso não vou colocar, colocar aqui o spec, aí aqui eu vou utilizar o secret name, aí aqui eu tenho colocar o setname veronese net secret

**[01:53]** e aqui eu vou botar o meu issuer have quem é o responsável por obter essa minha certificação? Quem é a minha unidade certificadora? Quem é a minha entidade certificadora? No caso eu vou colocar o meu o meu cluster issue. Poderia colocar um issue caso eu tivesse um que fosse no vault, que fosse em qualquer outro lugar, mas aqui eu só tenho um, vou colocar o que eu acabei de criar opa, find, opa, cluster, issue, o name, eu coloco aqui o let, opa let's encrypt homolog vou começar utilizando o de homologação dns names aqui eu vou colocar os meus domínios que eu vou certificar no caso veronese.net posso colocar aqui outros também sem problema nenhum beleza então tá aqui já tá configurado eu vou aplicar esse cara ver se está funcionando ctrl, fly, f, certificado opa ah, botei u

**[03:40]** deixa eu salvar aqui o arquivo faz certo que dá certo agora foi vou instalar agora esse cara kubectl get certificate olha lá, ele ainda não está pronto vamos dar uma olhada no Describe. CUBCTL, Describe Certificate. Aqui, ó. Ele vai falando, ó. Ainda não existe, aí tá armazenando a chave privada, tá criando aqui o meu Cert request e daqui a pouco mais um tempinho ele vai lá e cria para mim a chave aqui ó já criou a chave para mim se eu instalar agora get certificate tá lá ó tá como válido então beleza eu já tenho aqui a minha chave para utilizar com https o que falta agora eu alterar o meu ingresso route na verdade incluir o ingresso route de conexão segura web que é o web security então eu vou criar aqui um outro route vou até copiar esse route aqui que a gente já tem deixa eu pegar ele aqui e vou botar esse route tls certo já coloco ele utilizando o tls e aqui eu coloco a mesma coisa vou ter que ter dois. Eu vou ter que ter o web e o web security.

**[05:25]** Então eu venho aqui, adiciono o tls. E aqui eu coloco o web security como endpoint. O host eu mantenho. O rule também. Isso aqui também mantém. O que eu vou alterar é incluir o tls aqui. Certo? E aqui eu coloco o secret name, opa, secret name. Qual vai ser o secret name? O que eu coloquei lá no certificado, no caso, esse aqui. Vem aqui, coloca nesse cara, websecure. Então, revisando aqui, WebSecure. Coloco aqui um outro nome, porque eu preciso ter os dois. Coloco aqui o rule.

**[06:13]** No caso aqui, esse rule já estava, né? Coloco também aqui o meu TLS Secret Name, Veronese Net Secret. Tem que bater com o meu certificado aqui, certo? Aplico esse cara de novo, kubectl, apply, de novo não, esse cara é um route novo, né? Apply, f, ingress, aplico, ah, criou, vamos dar uma olhada get ingress route eu tenho agora a minha rota com TRS vou fazer um teste aqui pegando o veronese net ah não, aqui ele foi com um HTP HTPF dois pontos barra barra ah lá, ele diz que o certificado não tem autoridade válida, por quê? Porque a gente está utilizando homologação mas não tem problema, eu quero ir eu sei que não é seguro e está ok.

**[07:28]** Não está seguro ainda. Ele ainda está falando que está com problema. O que eu vou fazer agora? Eu vou mudar para a produção. Para ele utilizar a URL correta de produção para ele pegar um certificado realmente válido. Como é que eu faço isso? É muito simples simples eu vou simplesmente alterar aqui o meu certificado ao invés de utilizar aqui homolog eu vou utilizar prod aí ele vai lá e vai alterar para mim o issue que ele vai estar utilizando aí eu venho aqui, tranquilo, kubectl, apply f, certificado, aplico, já mudou, kubectl, get certified, Certificate Ainda está falso Vamos dar uma olhada no describe CUBICTR Describe Certificate Olha lá, agora foi o tempo de eu acertar ele e já validou.

**[08:56]** Olha lá, já está válido. Se eu vier aqui agora, dou um refresh. Deixa eu tentar abrir aqui novamente veronese.net olha lá, ele foi de... opa, não foi no https, faz certo que dá certo veronese.net Agora ele foi, não reclamou mais que o certificado não era válido e está aqui. Conexão segura. Então aqui a gente consegue criar o nosso certificado TLS para poder trabalhar com HTTPS utilizando o Cert Manager. O que que eu aconselho vocês a fazer?

**[09:49]** Quando você tiver construindo sua pipeline de entrega contínua, fazendo seu deploy contínuo, se você for trabalhar com o ambiente de homologação, utiliza o certificado lá apontando para homologação, porque assim você não faz requisições excessivas lá para a sua entidade certificadora e acaba gerando alguma dúvida se você realmente está querendo gerar um certificado ou se você não é um robô tentando criar vários certificados. Então, quando você for utilizar um ambiente de homologação, utiliza sempre aquela URL de homologue. Quando você for subir para um ambiente de produção, ou que você realmente precisa de uma conexão segura, às vezes, vamos lá, ambiente de homologação é num ambiente aberto, que tá tá público também você quer colocar um interesse ok não tem problema mas cuidado com as requisições excessivas sempre que você tiver testando for colocar esse ambiente numa parte lá de deve deve putz não utiliza não faz sentido mas coloque sempre homologue quando você for fazer teste ou uma parte online que você vai ainda e construir ela tá senão isso pode gerar problema pra você se for fazer repetidas vezes ok então é isso pessoal aqui a gente fecha o uso do set manager

---

← [Criando os Issuers de Homologação e Produção](../m27-cert-manager-e-lets-encrypt/dp15-m27-a04-criando-os-issuers-de-homologacao-e-producao.md)
