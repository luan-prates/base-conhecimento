---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "O Ciclo de Vida de um Pod"
aula: 4
titulo: "Init Container"
duracao: "00:50"
status: transcrita
conteudo_id: 126
video_id: "0f7502e2-8fc0-4ab9-b987-034df7d43e80"
temas: []
---

# Init Container

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [O Ciclo de Vida de um Pod](dp15-m16-o-ciclo-de-vida-de-um-pod.md)

← [Post Start e Pré Stop](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a03-post-start-e-pre-stop.md) · [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a05-init-container.md) →

## Transcrição

**[00:00]** Em alguns momentos o seu pod pode precisar de um processo de inicialização, executar uma migration, obter arquivos de inicialização, enfim, qualquer projeto que não está ligado diretamente ao processo, mas é primordial para o funcionamento. É uma boa prática que o processo de inicialização não fique ali junto com o processo inicial, então para isso existe o InitContainer. Com o InitContainer, você cria um container que vai ser executado apenas para preparar o terreno para a execução do seu container principal. Na verdade, você pode usar quantos containers de inicialização você quiser. E é bom ter em mente que caso um InitContainer não seja finalizado com sucesso, o pod não vai ser inicializado.

**[00:46]** Vamos dar uma olhada nesse processo do init container na prática.

---

← [Post Start e Pré Stop](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a03-post-start-e-pre-stop.md) · [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a05-init-container.md) →
