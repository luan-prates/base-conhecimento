---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "OCI e Runc e Containerd na prática"
aula: 9
titulo: "Tutorial de instalação e execução do runc"
duracao: ""
status: material
conteudo_id: 14586
video_id: ""
temas: []
---

# Tutorial de instalação e execução do runc

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [OCI e Runc e Containerd na prática](f404-m03-oci-e-runc-e-containerd-na-pratica.md)

← [Executando container com runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a08-executando-container-com-runc.md) · [Executando container utilizando containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a10-executando-container-utilizando-containerd.md) →

## Conteúdo

#### 1. Instalação dos Componentes Necessários

##### Instalando `containerd` e `runc`

Primeiro, precisamos instalar o `containerd` e o `runc`. Siga os comandos abaixo para realizar a instalação:

```

# Atualize os pacotes do sistema
sudo apt-get update

# Instale o containerd
sudo apt-get install -y containerd curl

# Baixe e instale o runc
curl -L https://github.com/opencontainers/runc/releases/download/v1.2.0/runc.arm64 -o runc
chmod +x runc
sudo mv runc /usr/local/bin/
```

##### Instalando o Docker (para Gerenciamento de Imagens)

Para facilitar o gerenciamento de imagens, usaremos o Docker. Ele será utilizado para baixar e manipular imagens, mas não para gerenciar diretamente os containers.

```

sudo apt-get install -y docker-ce docker-ce-cli
docker --version
sudo usermod -aG docker $USER
sudo systemctl enable docker
sudo systemctl start docker
```

#### 2. Preparando o Root Filesystem (rootfs)

Para criar um container, precisamos preparar o sistema de arquivos raiz (rootfs). Vamos baixar uma imagem de exemplo e extrair seu conteúdo para um diretório específico.

```

# Baixe a imagem do Alpine Linux
sudo docker pull alpine

# Crie um diretório para o rootfs
mkdir rootfs

# Extraia a imagem do Alpine para o diretório rootfs
CONTAINER_ID=$(sudo docker create alpine)
sudo docker export $CONTAINER_ID | sudo tar -C rootfs -xvf -
cd rootfs
```

#### 3. Criando o Arquivo de Configuração (`config.json`)

Para que o `runc` execute o container, precisamos de um arquivo `config.json`, que define as configurações de execução. Vamos criar um arquivo de especificação usando o `runc spec` e editá-lo conforme necessário.

```

# Crie um arquivo de especificação padrão
cd rootfs
runc spec
```

O comando acima gera um arquivo `config.json` padrão. Veja um exemplo de configuração:

```

{
  "ociVersion": "1.0.2",
  "process": {
    "terminal": true,
    "user": {
      "uid": 0,
      "gid": 0
    },
    "args": [
      "sh"
    ],
    "env": [
      "PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
    ],
    "cwd": "/",
    "rlimits": [
      {
        "type": "RLIMIT_NOFILE",
        "hard": 1024,
        "soft": 1024
      }
    ],
    "noNewPrivileges": true},
  "root": {
    "path": "rootfs",
    "readonly": true},
  "hostname": "meucontainer",
  "mounts": [
    {
      "destination": "/proc",
      "type": "proc",
      "source": "proc"
    },
    {
      "destination": "/dev",
      "type": "tmpfs",
      "source": "tmpfs",
      "options": [
        "nosuid",
        "strictatime",
        "mode=755",
        "size=65536k"
      ]
    }
  ],
  "linux": {
    "namespaces": [
      {
        "type": "pid"
      },
      {
        "type": "network"
      },
      {
        "type": "ipc"
      },
      {
        "type": "uts"
      },
      {
        "type": "mount"
      }
    ]
  }
}
```

#### 4. Executando o Container com `runc`

Agora que o `rootfs` está preparado e o `config.json` está configurado, podemos iniciar o container usando o `runc`.

```

# Execute o container com o runc
sudo runc run meucontainer
```

Em uma nova aba do terminal, você pode listar os containers em execução:

```

# Liste os containers em execução
sudo runc list
```

Para visualizar os processos do container `meucontainer`, use:

```

# Veja o processo do container em execução
ps aux | grep meucontainer
```

Este comando mostrará uma tabela com os containers ativos, incluindo informações como ID, estado atual, PID e tempo de criação.

Para parar o container, use o comando abaixo:

```

# Pare o container em execução
sudo runc kill meucontainer KILL
```

---

← [Executando container com runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a08-executando-container-com-runc.md) · [Executando container utilizando containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a10-executando-container-utilizando-containerd.md) →
