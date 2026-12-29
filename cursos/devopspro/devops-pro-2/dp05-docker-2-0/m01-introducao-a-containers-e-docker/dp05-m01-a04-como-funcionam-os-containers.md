---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Introdução a Containers e Docker"
aula: 4
titulo: "Como funcionam os containers ?"
duracao: "01:06"
status: transcrita
conteudo_id: 450
video_id: "556c69f5-867b-462b-8036-02918a02d8d1"
temas: []
---

# Como funcionam os containers ?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Introdução a Containers e Docker](dp05-m01-introducao-a-containers-e-docker.md)

← [VM vs Containers](../m01-introducao-a-containers-e-docker/dp05-m01-a03-vm-vs-containers.md) · [Antes de falarmos sobre containers, vamos falar de Linux](../m01-introducao-a-containers-e-docker/dp05-m01-a05-antes-de-falarmos-sobre-containers-vamos-falar-de.md) →

## Transcrição

**[00:00]** Olha, um ponto muito comum que acontece quando começa a aprender containers e aprender o Docker é achar que o Docker é que criou essa tecnologia de containers. E não é bem assim. Container é uma tecnologia que está no Linux há muito tempo. O uso de containers é feito por uma combinação de tecnologias do kernel do Linux. Principalmente o namespace e o cgroups o que o docker fez foi montar um ferramental em cima dessas tecnologias para facilitar a criação de containers então para você entender melhor isso entender porque que o container ele não tem ali um isolamento a nível de sistema operacional que ele utiliza o mesmo kernel do sistema operacional host como eu mostrei para você no último vídeo vamos ver na prática a criação de containers do zero utilizando só o Linux mas antes eu preciso contextualizar você aqui em relação a alguns recursos do Linux

---

← [VM vs Containers](../m01-introducao-a-containers-e-docker/dp05-m01-a03-vm-vs-containers.md) · [Antes de falarmos sobre containers, vamos falar de Linux](../m01-introducao-a-containers-e-docker/dp05-m01-a05-antes-de-falarmos-sobre-containers-vamos-falar-de.md) →
