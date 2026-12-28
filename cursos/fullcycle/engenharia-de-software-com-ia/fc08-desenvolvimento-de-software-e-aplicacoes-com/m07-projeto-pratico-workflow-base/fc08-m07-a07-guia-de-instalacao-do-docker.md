---
tipo: material
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 7
titulo: "Guia de instalação do Docker"
duracao: ""
status: material
conteudo_id: 17649
video_id: ""
temas: []
---

# Guia de instalação do Docker

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Configurando Docker no projeto](../m07-projeto-pratico-workflow-base/fc08-m07-a06-configurando-docker-no-projeto.md) · [Prova dos noves - Usando a IA crua](../m07-projeto-pratico-workflow-base/fc08-m07-a08-prova-dos-noves-usando-a-ia-crua.md) →

Material: <https://gist.github.com/argentinaluiz/211ac4389a3d6fefede270c01b2acb5c>

## Conteúdo do material

### Guia: Instalação do Docker

#### Windows

Siga o tutorial completo no repositório: https://github.com/codeedu/wsl2-docker-quickstart

Lá você encontra o passo a passo para habilitar o WSL2, instalar o Docker Desktop (ou rodar o Docker Engine direto no WSL2 sem Desktop) e as configurações de performance recomendadas.

---

#### Linux

Siga a documentação oficial do Docker para Linux: https://docs.docker.com/engine/install/

Lá você encontra instruções para Ubuntu, Debian, Fedora e outras distribuições, incluindo a configuração do repositório oficial e a instalação do Docker Engine com Compose e BuildKit.

> 💡 Não use os pacotes `docker.io` do apt padrão — geralmente estão desatualizados.

> 💡 O **Docker Desktop** também está disponível para Linux e pode melhorar a experiência com uma interface gráfica para gerenciar containers, imagens e volumes: https://docs.docker.com/desktop/install/linux/

---

#### macOS

Siga a documentação oficial do Docker para macOS: https://docs.docker.com/desktop/install/mac-install/

- **Apple Silicon (M1/M2/M3/M4):** baixe a versão Apple Silicon
- **Intel:** baixe a versão Intel/AMD64

> 💡 Imagens sem build arm64 rodam via emulação Rosetta. Funciona, mas é mais lento. Priorize imagens multi-arch.

---

#### Validação (todos os SOs)

Após a instalação, execute `docker version`, `docker compose version` e `docker run hello-world` para confirmar que tudo está funcionando.

---

← [Configurando Docker no projeto](../m07-projeto-pratico-workflow-base/fc08-m07-a06-configurando-docker-no-projeto.md) · [Prova dos noves - Usando a IA crua](../m07-projeto-pratico-workflow-base/fc08-m07-a08-prova-dos-noves-usando-a-ia-crua.md) →
