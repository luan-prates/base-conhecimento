---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Repositórios Privados"
aula: 1
titulo: "Introdução"
duracao: "02:06"
status: transcrita
conteudo_id: 722
video_id: "3f67c1fb-dd31-485f-acb0-8da318fb7b5f"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Repositórios Privados](dp06-m09-repositorios-privados.md)

← [Boas práticas para Labels e Annotations](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a18-boas-praticas-para-labels-e-annotations.md) · [Montando o repositório privado](../m09-repositorios-privados/dp06-m09-a02-montando-o-repositorio-privado.md) →

## Transcrição

**[00:00]** Fala aí galera, beleza? Bom, nesse capítulo aqui a gente vai entender como trabalhar com repositórios privados no Kubernetes. Porque o que acontece? Até agora a gente trabalhou lá com o Docker Hub, tranquilo, mas com as nossas imagens publicadas de forma pública. Qualquer pessoa pode acessar aí as nossas imagens. E a gente sabe que em um ambiente corporativo, onde as grandes empresas vão colocar as suas aplicações para rodar no seu ambiente, seja na AWS, no Azure, não importa, as imagens não vão ficar publicadas para que qualquer pessoa consiga acessar. Tem muita segurança em relação ao que está sendo desenvolvido.

**[00:47]** Então, nesse capítulo aqui, eu vou mostrar para você como trabalhar dessa forma. E é extremamente importante você saber justamente para você trabalhar de forma segura no seu ambiente, não importa onde você esteja, até para os seus projetos pessoais pode ser que você não queira divulgar e eu vou te mostrar como conectar um repositório privado no cluster kubernetes é importante o seguinte aqui nesse capítulo eu vou mostrar como trabalhar com o docker hub mas você pode utilizar o conhecimento aqui para qualquer tipo de repositório você pode utilizar por repositório de imagens de containers da AWS, do Azure, do Google, não importa. E quando a gente for falar em ambiente de nuvem, DevOps na nuvem, no nosso módulo de DevOps na nuvem, eu vou mostrar pra você exatamente como trabalhar com cada um desses caras de forma privada.

**[01:46]** Então você vai aprender também dos outros, mas o conhecimento aqui você pode replicar em qualquer um deles, certo? Então aqui a gente vai aprender como trabalhar com repositório privado, como criar as credenciais de acesso no Kubernetes e como vincular isso no deploy. Vamos lá que tem muita coisa aqui para você aprender em relação à segurança da sua imagem.

---

← [Boas práticas para Labels e Annotations](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a18-boas-praticas-para-labels-e-annotations.md) · [Montando o repositório privado](../m09-repositorios-privados/dp06-m09-a02-montando-o-repositorio-privado.md) →
