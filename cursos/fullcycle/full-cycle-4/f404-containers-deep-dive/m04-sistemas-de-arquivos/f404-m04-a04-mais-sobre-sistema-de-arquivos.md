---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Sistemas de arquivos"
aula: 4
titulo: "Mais sobre sistema de arquivos"
duracao: ""
status: material
conteudo_id: 14590
video_id: ""
temas: []
---

# Mais sobre sistema de arquivos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Sistemas de arquivos](f404-m04-sistemas-de-arquivos.md)

← [Sys, mqueue e debugfs](../m04-sistemas-de-arquivos/f404-m04-a03-sys-mqueue-e-debugfs.md) · [Resumo de todos topicos](../m04-sistemas-de-arquivos/f404-m04-a05-resumo-de-todos-topicos.md) →

## Conteúdo

##### Sistemas de Arquivos Utilizados em Containers

Os containers utilizam diversos sistemas de arquivos especiais que desempenham um papel crucial na forma como eles interagem com o sistema operacional, garantem o isolamento e oferecem acesso aos recursos do kernel. Esses sistemas de arquivos fornecem diferentes funcionalidades, que variam desde armazenamento temporário em memória até acesso a informações do kernel. Aqui vamos explorar os principais sistemas de arquivos usados em containers: **tmpfs**, **procfs**, **sysfs**, **mqueue** e **debugfs**.

##### tmpfs (Armazenamento Temporário em Memória)

**tmpfs** é um sistema de arquivos temporário que armazena dados na memória RAM. Ele combina as funcionalidades de um sistema de arquivos e da memória volátil, oferecendo uma área de armazenamento extremamente rápida. Em containers, o tmpfs é muito útil para armazenar dados que não precisam ser persistidos após a reinicialização ou destruição do container.

- **Principais Características**:

   - É montado na memória RAM, proporcionando acesso muito rápido aos dados.
   - Todos os dados armazenados em tmpfs são voláteis e serão perdidos após a reinicialização do container.
   - É útil para armazenar dados temporários, como caches ou arquivos intermediários.
- **Principais Pastas Montadas com tmpfs**:

   - **/dev**: Muitas vezes montado como tmpfs para armazenar dispositivos que são criados e destruídos dinamicamente.
   - **/run**: Usado para armazenar dados de execução, como arquivos de PID ou soquetes.
   - **/dev/shm**: Um sistema de memória compartilhada usado para comunicação entre processos (IPC).
- **Pontos Relevantes e Relacionamentos**:

   - O tmpfs é frequentemente usado em conjunto com outros sistemas de arquivos como **procfs** e **mqueue** para fornecer áreas temporárias de armazenamento de dados de processos e comunicação, garantindo isolamento e alta performance. No entanto, não há uma dependência direta entre tmpfs e outros sistemas, apenas uma utilização em conjunto para determinadas funcionalidades.

##### procfs (Interface para Informações do Kernel)

**procfs** é um sistema de arquivos virtual que fornece uma interface para acessar informações sobre o kernel e os processos em execução. Diferente dos sistemas de arquivos tradicionais, ele não armazena dados em disco, mas sim informações geradas dinamicamente pelo kernel em tempo real.

- **Principais Características**:

   - É usado para acessar informações do sistema, como utilização de CPU, memória, informações sobre processos, entre outros.
   - Montado tipicamente em **/proc** dentro do container, fornecendo acesso ao estado do kernel.
- **Principais Pastas e Arquivos em /proc**:

   - **/proc/cpuinfo**: Contém informações detalhadas sobre o processador.
   - **/proc/meminfo**: Fornece estatísticas sobre o uso da memória.
   - **/proc/[PID]**: Contém informações sobre um processo específico, onde [PID] é o ID do processo.
   - **/proc/mounts**: Lista todos os sistemas de arquivos atualmente montados.
- **Pontos Relevantes e Relacionamentos**:

   - O **procfs** não depende diretamente de outros sistemas de arquivos, mas serve como uma fonte de informações para vários outros, incluindo **mqueue** e **sysfs**, que se beneficiam dos dados fornecidos pelo **procfs** para entender o estado do sistema e dos processos.
   - O **mqueue** não acessa diretamente os dados do **procfs**, mas as informações do **procfs** podem ser usadas indiretamente para monitorar processos que utilizam filas de mensagens.

##### sysfs (Interação com Dispositivos e Módulos)

**sysfs** é um sistema de arquivos virtual que fornece uma visão hierárquica dos dispositivos e módulos do kernel. Ele foi introduzido para facilitar a interação entre o kernel e o espaço de usuário, substituindo partes do **procfs** que estavam relacionadas à configuração de dispositivos.

- **Principais Características**:

   - Montado em **/sys**, o **sysfs** oferece uma forma estruturada de interagir com dispositivos e seus atributos.
   - Permite que aplicativos e usuários leiam e modifiquem configurações de hardware e módulos do kernel.
- **Principais Pastas em /sys**:

   - **/sys/class**: Contém classes de dispositivos, como dispositivos de rede e discos.
   - **/sys/block**: Fornece informações sobre dispositivos de bloco, como discos e partições.
   - **/sys/devices**: Mostra todos os dispositivos conectados ao sistema, estruturados de forma hierárquica.
- **Pontos Relevantes e Relacionamentos**:

   - **sysfs** complementa o **procfs** ao fornecer informações detalhadas sobre dispositivos de hardware, enquanto o **procfs** se concentra em processos e estados do kernel.
   - Não há uma dependência direta entre **sysfs** e **procfs**, mas eles se complementam para fornecer uma visão completa do sistema e seus dispositivos.

##### mqueue (Filas de Mensagens para IPC)

**mqueue** é um sistema de arquivos que oferece suporte a filas de mensagens POSIX. Ele é utilizado para comunicação entre processos (IPC) através de mensagens assíncronas, permitindo que processos diferentes troquem informações de forma segura e eficiente.

Mensagens POSIX (Portable Operating System Interface) são um padrão para comunicação entre processos, permitindo que informações sejam enviadas entre diferentes processos de forma organizada e assíncrona, garantindo compatibilidade e eficiência em sistemas UNIX e similares.

- **Principais Características**:

   - Montado em **/dev/mqueue** dentro de containers.
   - Oferece uma forma eficiente de comunicação entre processos, sendo utilizado em sistemas que precisam de alta performance na troca de mensagens.
- **Pastas e Arquivos**:

   - **/dev/mqueue**: Contém as filas de mensagens criadas pelos processos. Cada fila é representada como um arquivo neste diretório.
- **Pontos Relevantes e Relacionamentos**:

   - O **mqueue** opera de forma independente e não acessa diretamente os dados do **procfs**. No entanto, a administração do sistema pode usar **procfs** para monitorar os processos que interagem com **mqueue**.
   - **mqueue** é um sistema de arquivos independente e não depende de **tmpfs** para ser montado. **tmpfs** pode ser usado em conjunto para fornecer armazenamento temporário, mas essa é uma escolha de configuração e não uma dependência.

##### debugfs (Depuração do Kernel)

**debugfs** é um sistema de arquivos criado para fins de depuração do kernel. Ele permite acessar informações detalhadas e às vezes sensíveis do kernel, sendo uma ferramenta essencial para desenvolvedores que precisam depurar o comportamento do sistema.

- **Principais Características**:

   - É geralmente montado manualmente apenas quando necessário, tipicamente em **/sys/kernel/debug**.
   - Fornece acesso a informações que não estão disponíveis no **procfs** ou **sysfs**.
- **Pastas em /sys/kernel/debug**:

   - Contém várias pastas e arquivos que permitem interagir com diferentes subsistemas do kernel.
   - Por exemplo, **/sys/kernel/debug/tracing** oferece ferramentas para monitoramento de eventos do kernel.
- **Pontos Relevantes e Relacionamentos**:

   - **debugfs** não depende diretamente de **procfs** ou **sysfs**, mas fornece informações complementares para depuração que não estão disponíveis nesses outros sistemas de arquivos. Ele é especialmente útil quando são necessários dados detalhados sobre a execução do kernel que não podem ser encontrados em outras fontes.

##### Comparando os Sistemas de Arquivos

| Sistema de Arquivos | Propósito Principal | Local de Montagem | Características Chave | Relacionamentos (Complementares) |
|---|---|---|---|---|
| **tmpfs** | Armazenamento temporário em memória | /dev, /run, /dev/shm | Armazenamento rápido, volátil | Usado com **procfs** e **mqueue** |
| **procfs** | Interface para informações do kernel | /proc | Informativo, acesso a processos e kernel | Complementa **mqueue** e **sysfs** |
| **sysfs** | Interação com dispositivos e módulos | /sys | Estrutura hierárquica de dispositivos | Complementa **procfs** |
| **mqueue** | Filas de mensagens para IPC | /dev/mqueue | Comunicação assíncrona entre processos | Monitorado via **procfs** |
| **debugfs** | Depuração do kernel | /sys/kernel/debug | Informativo, acesso detalhado para debugging | Complementa **procfs** e **sysfs** |

##### Resumo

Os sistemas de arquivos usados em containers são fundamentais para garantir que eles possam operar de maneira isolada, eficiente e com acesso limitado aos recursos do sistema host. Cada um desses sistemas de arquivos possui uma função específica, que vai desde o armazenamento temporário em memória (**tmpfs**) até a depuração do kernel (**debugfs**). Eles trabalham de forma independente, mas podem se complementar para garantir que os containers tenham tudo o que precisam para funcionar corretamente, mantendo a segurança e o isolamento.

---

← [Sys, mqueue e debugfs](../m04-sistemas-de-arquivos/f404-m04-a03-sys-mqueue-e-debugfs.md) · [Resumo de todos topicos](../m04-sistemas-de-arquivos/f404-m04-a05-resumo-de-todos-topicos.md) →
