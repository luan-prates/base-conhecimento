---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Introdução ao mundo dos containers"
aula: 6
titulo: "Criando ambiente isolado com unshare"
duracao: ""
status: material
conteudo_id: 14564
video_id: ""
temas: []
---

# Criando ambiente isolado com unshare

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Introdução ao mundo dos containers](f404-m01-introducao-ao-mundo-dos-containers.md)

← [Isolamento de recursos com namespaces e cgroups](../m01-introducao-ao-mundo-dos-containers/f404-m01-a05-isolamento-de-recursos-com-namespaces-e-cgroups.md) · [Criando cgroup e rodando teste de carga](../m01-introducao-ao-mundo-dos-containers/f404-m01-a07-criando-cgroup-e-rodando-teste-de-carga.md) →

## Conteúdo

##### Criando um Ambiente Isolado com `unshare`

O comando **`unshare`** é usado para criar namespaces, isolando recursos como PID, rede, sistema de arquivos, etc. Neste exemplo, criaremos um novo namespace de **PID**, **rede** e **sistema de montagem**, e iniciaremos um **bash** dentro desse ambiente isolado.

```

sudo unshare -p -m -n -f --mount-proc bash
```

- **`p`**: Cria um novo namespace de PID, onde os processos terão IDs independentes do sistema principal.
- **`m`**: Cria um novo namespace de montagem, isolando o sistema de arquivos.
- **`n`**: Cria um novo namespace de rede, isolando as interfaces de rede.
- **`f`**: Força a criação do novo processo no namespace.
- **`-mount-proc`**: Monta o sistema de arquivos `/proc` dentro do namespace, permitindo visualizar apenas os processos do ambiente isolado.

##### Identificando o Processo `bash` Criado pelo `unshare`

Depois de iniciar o `bash` com `unshare`, ele será o **PID 1** dentro do namespace, mas precisamos do **PID global** para mover o processo para o cgroup. Para identificar esse PID:

1. 

  Em outro terminal, execute:

```

 ps -ef | grep unshare
```

2. 

  Você verá uma lista de processos relacionados ao comando `unshare`. Procure pelo **PID** do `unshare` (geralmente, o último da cadeia).
3. 

  Use o comando **`pstree`** para visualizar a árvore de processos e identificar o `bash` iniciado pelo `unshare`:

```

 pstree -p <PID_DO_UNSHARE>
```

   - Substitua `<PID_DO_UNSHARE>` pelo PID que você encontrou. O PID do `bash` será listado como um filho do `unshare`.

---

← [Isolamento de recursos com namespaces e cgroups](../m01-introducao-ao-mundo-dos-containers/f404-m01-a05-isolamento-de-recursos-com-namespaces-e-cgroups.md) · [Criando cgroup e rodando teste de carga](../m01-introducao-ao-mundo-dos-containers/f404-m01-a07-criando-cgroup-e-rodando-teste-de-carga.md) →
