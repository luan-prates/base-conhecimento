---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "OCI e Runc e Containerd na prática"
aula: 11
titulo: "Tutorial de execução do containerd"
duracao: ""
status: material
conteudo_id: 14593
video_id: ""
temas: []
---

# Tutorial de execução do containerd

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [OCI e Runc e Containerd na prática](f404-m03-oci-e-runc-e-containerd-na-pratica.md)

← [Executando container utilizando containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a10-executando-container-utilizando-containerd.md) · [Sistemas de arquivos](../m04-sistemas-de-arquivos/f404-m04-a01-sistemas-de-arquivos.md) →

## Conteúdo

#### Gerenciando Containers com containerd

O `containerd` é um runtime mais completo que pode ser usado para gerenciar containers de forma mais automatizada. Vamos ver como usar alguns comandos básicos do `containerd` para gerenciar containers.

##### Passo 1: Iniciando o containerd

Primeiro, inicie o containerd como um serviço:

```

# Inicie o serviço containerd
sudo systemctl start containerd
```

##### Passo 2: Listando Containers em Execução

Para listar os containers em execução com o `containerd`, use o comando:

```

# Liste os containers em execução
sudo ctr tasks list
```

Este comando exibirá uma lista dos containers ativos e suas informações.

##### Passo 3: Baixando Imagem do Alpine

Agora, vamos usar o `ctr` para baixar a imagem do Alpine:

```

# Baixe a imagem do Alpine usando o containerd
sudo ctr image pull docker.io/library/alpine:latest
```

##### Passo 4: Criando e Executando um Container

Com a imagem do Alpine baixada, crie e execute o container:

```

# Crie e execute o container
sudo ctr run --rm -t docker.io/library/alpine:latest meucontainer /bin/sh
```

Este comando cria e executa um container usando a imagem do Alpine, abrindo um shell interativo.

##### Passo 5: Listando Novamente os Containers em Execução

Para verificar os containers em execução:

```

# Liste os containers em execução
sudo ctr tasks list
```

##### Passo 6: Removendo container em execução

Para parar um container em execução, utilize o comando `ctr task kill`:

---

← [Executando container utilizando containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a10-executando-container-utilizando-containerd.md) · [Sistemas de arquivos](../m04-sistemas-de-arquivos/f404-m04-a01-sistemas-de-arquivos.md) →
