---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Cert-Manager e Let’s Encrypt"
aula: 1
titulo: "Introdução"
duracao: "03:13"
status: transcrita
conteudo_id: 202
video_id: "3fcd8a00-cecd-4ca5-951f-1382016ae86a"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Cert-Manager e Let’s Encrypt](dp15-m27-cert-manager-e-lets-encrypt.md)

← [Dashboard](../m26-traefik/dp15-m26-a06-dashboard.md) · [Instalação](../m27-cert-manager-e-lets-encrypt/dp15-m27-a02-instalacao.md) →

## Transcrição

**[00:00]** Bom pessoal, um ponto muito importante quando você está trabalhando com aplicações, principalmente webs, é a parte de segurança. E um fundamento básico de segurança é habilitar o HTTPS. E para utilizar o HTTPS, eu preciso ter o certificado TLS. E para lidar com isso no Kubernetes, existe uma ferramenta chamada SetManager. O SetManager é um gerenciador de certificados por Kubernetes. Com ele é possível gerenciar certificados de diversas origens. Let's Encrypt, Vault, Venify e até chaves simples. Aqueles certificados autogerenciados ou autoassinados. Então, ele não só ajuda a gerenciar os certificados de diversas origens, mas ele também verifica a validade dos certificados e renova quando está perto de expirar. Então você não precisa ficar se preocupando com a expiração do certificado, que ele vai lá e renova para você. E para trabalhar com o Set Manager, é preciso entender alguns elementos que formam a arquitetura dele.

**[01:08]** Eu tenho aqui o site do Set Manager, onde ele tem aqui um diagrama mostrando exatamente isso. Então, eu tenho o Issue e o Cluster Issue, que representam a autoridade certificadora do certificado que você vai utilizar. Todo certificado precisa ter uma autoridade vinculada para ser criado. Quando declaro um cluster issuer, ele pode ser usado para o cluster Kubernetes todo. Então, se eu criar um cluster issuer, eu posso reaproveitar ele em todo o cluster kubernetes quando eu utilizo o issuer ele é criado por namespace então é importante estar ligado nisso porque se eu utilizar um issuer ele vai só ser utilizado no namespace utilizando o cluster issuer beleza ele vai funcionar de boa é bem parecido com o role e o cluster role do RBAC no Kubernetes.

**[02:06]** O certificated é o certificado que vai ser utilizado e renovado. O certificated sempre tem um issue ou um cluster issue vinculado a ele. E tem mais. Sempre que eu crio um certificated, ele cria também um certificate request, que é a requisição do certificado para o meu issuer ok eu também tenho o secret do kubernetes você já conhece que vão armazenar essas chaves tls lá que vão ser geradas pelo certificate então aqui o diagrama fala exatamente isso aqui ó, eu tenho os issuers que podem ser também cursor issuer e eu tenho aqui ó, leds encrypt, aqui eu tenho leds encrypt staging, leds encrypt prod, tem um voucher, tem um vanify, tem uma porrada de opções aqui eu tenho o set manager, né, que é o meu produto set manager e aqui os certificados, aqui ó, ele vai botando o domínio e vai botando o issuer que é responsável por ele.

**[03:10]** E aqui no Kubernetes ele armazena os secrets.

---

← [Dashboard](../m26-traefik/dp15-m26-a06-dashboard.md) · [Instalação](../m27-cert-manager-e-lets-encrypt/dp15-m27-a02-instalacao.md) →
