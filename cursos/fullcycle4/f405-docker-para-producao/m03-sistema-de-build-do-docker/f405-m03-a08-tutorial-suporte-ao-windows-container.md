---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Sistema de build do Docker"
aula: 8
titulo: "Tutorial - Suporte ao Windows Container"
duracao: ""
status: material
conteudo_id: 16427
video_id: ""
temas: []
---

# Tutorial - Suporte ao Windows Container

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Sistema de build do Docker](f405-m03-sistema-de-build-do-docker.md)

← [Build com windows](../m03-sistema-de-build-do-docker/f405-m03-a07-build-com-windows.md) · [Inspecionando manifestos de imagens](../m03-sistema-de-build-do-docker/f405-m03-a09-inspecionando-manifestos-de-imagens.md) →

## Conteúdo

### Como habilitar o suporte a Windows Containers no Windows 10/11 e Windows Server

Este tutorial mostra como preparar seu ambiente para usar **Windows Containers** tanto em **ambientes de desenvolvimento (Windows 10/11)** quanto em **produção (Windows Server)**.

---

#### Windows 10/11 (Desenvolvimento)

##### Requisitos mínimos

Verifique se sua máquina atende aos seguintes requisitos:

- Windows 10 ou 11 com build **1607 ou superior**
- Edição **Pro** ou **Enterprise**
- **Hyper-V** habilitado

---

##### Passo a passo

###### 1. Habilitar recursos do Windows

- Pressione `Win + R`, digite `OptionalFeatures.exe` e pressione Enter.
- Marque as opções **"Containers"** e **"Hyper-V"**.
- Clique em **OK** e reinicie o computador quando solicitado.

###### 2. Instalar o Docker Desktop

- Acesse o site oficial da [Docker](https://www.docker.com/products/docker-desktop) e baixe o **Docker Desktop** para Windows.
- Durante a instalação, marque a opção: **"Use Windows Containers instead of Linux containers (recommended for Windows-only workloads)"**

**Importante:** Se você já instalou o Docker Desktop sem marcar essa opção, será necessário **desinstalar e reinstalar** o Docker para ativá-la.

###### 3. Alternar para Windows Containers

- Após a instalação, abra o Docker Desktop.
- No ícone da bandeja do sistema (perto do relógio), clique com o botão direito sobre o ícone do Docker.
- Clique em **"Switch to Windows Containers..."**.

Você pode voltar ao modo Linux a qualquer momento, clicando novamente no ícone e escolhendo **"Switch to Linux Containers..."**.

###### 4. Corrigir erro comum

Se ao alternar para Windows Containers surgir o erro:

> `Windows containers not enabled`

Execute o seguinte comando no PowerShell como Administrador:

```

Enable-WindowsOptionalFeature -Online -FeatureName $("Microsoft-Hyper-V", "Containers") -All
```

---

##### Conclusão

Após seguir esses passos, seu ambiente estará pronto para trabalhar com **Windows Containers**.

---

#### Windows Server (Produção)

Para habilitar o suporte a containers no **Windows Server**, siga a documentação oficial da Microsoft:

[https://learn.microsoft.com/en-us/virtualization/windowscontainers/quick-start/set-up-environment](https://learn.microsoft.com/en-us/virtualization/windowscontainers/quick-start/set-up-environment)

---

← [Build com windows](../m03-sistema-de-build-do-docker/f405-m03-a07-build-com-windows.md) · [Inspecionando manifestos de imagens](../m03-sistema-de-build-do-docker/f405-m03-a09-inspecionando-manifestos-de-imagens.md) →
