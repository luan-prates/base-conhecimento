---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Sistemas de arquivos"
aula: 8
titulo: "Referências e materiais adicionais"
duracao: ""
status: material
conteudo_id: 14595
video_id: ""
temas: []
---

# Referências e materiais adicionais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Sistemas de arquivos](f404-m04-sistemas-de-arquivos.md)

← [Consideracoes-finais](../m04-sistemas-de-arquivos/f404-m04-a07-consideracoes-finais.md)

## Conteúdo

#### Principais referências

Para aprofundar seu conhecimento e verificar as informações apresentadas no guia, recomendo os seguintes links e fontes:

1. 

  Open Containers Initiative (OCI) - runc: [https://github.com/opencontainers/runc](https://github.com/opencontainers/runc): Página oficial do `runc`, ferramenta usada para executar containers OCI.
2. 

  Docker Documentation: [https://docs.docker.com/](https://docs.docker.com/): Documentação oficial do Docker, abrangendo instalação, uso de imagens e manipulação de containers.
3. 

  containerd Documentation: [https://containerd.io/docs/](https://containerd.io/docs/): Documentação oficial do containerd, descrevendo como gerenciar containers e usar o CLI `ctr`.
4. 

  Linux Filesystem Hierarchy - tmpfs: [https://man7.org/linux/man-pages/man5/tmpfs.5.html](https://man7.org/linux/man-pages/man5/tmpfs.5.html): Explicação detalhada sobre o `tmpfs`, que é utilizado para diretórios temporários.
5. 

  Linux Kernel Documentation - procfs: [https://www.kernel.org/doc/Documentation/filesystems/proc.txt](https://www.kernel.org/doc/Documentation/filesystems/proc.txt): Informações sobre o sistema de arquivos `/proc`, que fornece informações sobre o sistema e processos.
6. 

  Linux Kernel Documentation - sysfs: [https://www.kernel.org/doc/html/latest/filesystems/sysfs.html](https://www.kernel.org/doc/html/latest/filesystems/sysfs.html): Informações sobre o `sysfs`, que fornece uma interface para o kernel expor dispositivos do sistema.
7. 

  cgroups - Control Groups: [https://man7.org/linux/man-pages/man7/cgroups.7.html](https://man7.org/linux/man-pages/man7/cgroups.7.html): Documentação oficial sobre `cgroups`, explicando como limitar e monitorar os recursos do sistema.
8. 

  POSIX Message Queues (mqueue): [https://man7.org/linux/man-pages/man7/mq_overview.7.html](https://man7.org/linux/man-pages/man7/mq_overview.7.html): Informações sobre as filas de mensagens `mqueue` usadas para comunicação entre processos.

#### Referências adicionais com maior especificidade

**Introdução aos Containers:**

- **Docker:** Uma das plataformas mais populares para trabalhar com containers. [**https://www.docker.com/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.docker.com%2F)
- **Kubernetes:** Sistema de orquestração de containers amplamente utilizado. [**https://kubernetes.io/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fkubernetes.io%2F)
- **O que são Containers?:** Uma explicação detalhada sobre o conceito de containers. [**https://www.redhat.com/pt-br/topics/containers/what-are-linux-containers**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.redhat.com%2Fpt-br%2Ftopics%2Fcontainers%2Fwhat-are-linux-containers)

**Namespaces e Isolamento de Recursos:**

- **Namespaces Linux:** Documentação do kernel sobre namespaces. [**https://man7.org/linux/man-pages/man7/namespaces.7.html**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fman7.org%2Flinux%2Fman-pages%2Fman7%2Fnamespaces.7.html)
- **Visão geral de Namespaces:** Artigo com exemplos práticos. [**https://lwn.net/Articles/531114/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Flwn.net%2FArticles%2F531114%2F)

**Cgroups e Controle de Recursos:**

- **Documentação do Kernel sobre Cgroups:** Informações detalhadas sobre cgroups. [**https://www.kernel.org/doc/html/latest/admin-guide/cgroup-v2.html**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.kernel.org%2Fdoc%2Fhtml%2Flatest%2Fadmin-guide%2Fcgroup-v2.html)
- **Introdução aos Cgroups:** Tutorial sobre o uso de cgroups. [**https://www.linux.com/topic/desktop/introduction-cgroups/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.linux.com%2Ftopic%2Fdesktop%2Fintroduction-cgroups%2F)

**Criação de um Container de Forma Manual:**

- **Artigo sobre criação manual de containers:** Passo a passo detalhado. [**https://medium.com/@teddyking/linux-containers-lxc-101-part-1-31961a90e971**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fmedium.com%2F%40teddyking%2Flinux-containers-lxc-101-part-1-31961a90e971) (Este artigo usa LXC, mas ilustra os princípios básicos)

**LXC - Linux Containers:**

- **Site oficial do LXC:** [**https://linuxcontainers.org/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Flinuxcontainers.org%2F)
- **Tutorial LXC:** [**https://linuxcontainers.org/lxc/getting-started/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Flinuxcontainers.org%2Flxc%2Fgetting-started%2F)

**Open Container Initiative (OCI):**

- **Site oficial da OCI:** [**https://opencontainers.org/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fopencontainers.org%2F)
- **Especificações da OCI:** Detalhes das especificações de runtime e imagem. [**https://github.com/opencontainers/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fgithub.com%2Fopencontainers%2F)

**Sistemas de Arquivos tmpfs, proc, sysfs, mqueue, debugfs, cgroups:**

- **tmpfs:** [**https://man7.org/linux/man-pages/man5/tmpfs.5.html**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fman7.org%2Flinux%2Fman-pages%2Fman5%2Ftmpfs.5.html)
- **proc:** [**https://man7.org/linux/man-pages/man5/proc.5.html**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fman7.org%2Flinux%2Fman-pages%2Fman5%2Fproc.5.html)
- **sysfs:** [**https://man7.org/linux/man-pages/man5/sysfs.5.html**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fman7.org%2Flinux%2Fman-pages%2Fman5%2Fsysfs.5.html)
- **mqueue:** [**https://man7.org/linux/man-pages/man7/mq_overview.7.html**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fman7.org%2Flinux%2Fman-pages%2Fman7%2Fmq_overview.7.html)
- **debugfs:** [**https://www.kernel.org/doc/Documentation/filesystems/debugfs.txt**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.kernel.org%2Fdoc%2FDocumentation%2Ffilesystems%2Fdebugfs.txt)
- **cgroupsfs:** A documentação do cgroups em si geralmente cobre o sistema de arquivos associado. Veja a documentação do kernel linkada acima.

**Containerd e runc:**

- **Containerd:** [**https://containerd.io/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fcontainerd.io%2F)
- **runc:** [**https://github.com/opencontainers/runc**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fgithub.com%2Fopencontainers%2Frunc)

**Container Runtimes - Populares:**

- **CRI-O:** [**https://cri-o.io/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fcri-o.io%2F)
- **Podman:** [**https://podman.io/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fpodman.io%2F)

**Docker, OCI e CNCF:**

- **CNCF (Cloud Native Computing Foundation):** [**https://www.cncf.io/**](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.cncf.io%2F)

---

← [Consideracoes-finais](../m04-sistemas-de-arquivos/f404-m04-a07-consideracoes-finais.md)
