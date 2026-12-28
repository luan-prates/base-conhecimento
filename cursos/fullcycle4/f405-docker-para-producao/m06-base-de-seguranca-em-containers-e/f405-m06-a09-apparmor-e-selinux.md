---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Base de segurança em containers e imagens"
aula: 9
titulo: "AppArmor e Selinux"
duracao: "06:57"
status: transcrita
conteudo_id: 16651
video_id: "020e2a85-6ca5-42fe-948b-3b0272ab8713"
temas: []
---

# AppArmor e Selinux

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Base de segurança em containers e imagens](f405-m06-base-de-seguranca-em-containers-e.md)

← [Seccomp](../m06-base-de-seguranca-em-containers-e/f405-m06-a08-seccomp.md) · [Conclusões sobre os recursos do Kernel do Linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a10-conclusoes-sobre-os-recursos-do-kernel-do-linux.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre AppArmor e CLinux, que são outros dois recursos que podem ser habilitados no kernel do Linux, para que a gente tenha mais segurança, uma no Linux e também nos containers. Eu vou dar uma pincelada nesses dois caras exatamente porque eles são mais chatos de configurar dependendo da máquina. Você não tem isso disponível no Kernel, por exemplo, no WSL isso não vem por padrão. Eu teria que pegar o Kernel do WSL, que até público, posso recompilá-lo e fazer essa habilitação, mas dá pra poder rodar em máquina virtual também. Mas o que é importante é que a gente entenda mais o conceito que envolve eles. Mas também eu coloquei muitos detalhes e como você pode brincar com eles aí na sua máquina da forma que você quiser. Então eles são dois recursos que podem ser instalados e eles ficam ali no nível do Kernel. Nós podemos pensar que em um nível mais complexo que nós temos grandes empresas com vários containers, várias aplicações, muitas necessidades de descrever segurança das pastas, capabilities, syscalls, configurar.

**[01:21]** Capabilities e Syscalls pode não ser muito efetivo uma vez pra você poder fazer reuso, relacionar isso com papéis que você tem dentro da organização. Então esses dois recursos, que eles são recursos que fazem a mesma coisa eles dão essa segurança mas eles trabalham de forma diferente todos os dois vão trabalhar com políticas de acesso e aqui nós já podemos imaginar um pouco de como que nós trabalhamos dentro das nossas aplicações usando RBAC, Role Based Access Control, que nós criamos ali um papel de usuário, se você é gerente, admin, e aí tem várias permissões, várias coisas configuradas, nós conseguimos aqui criar uma espécie de perfis e descrever o que é necessário. O AppArmor é mais simples que o CLinux e é mais usado em distribuições como Ubuntu, Debian, OpenSUSE.

**[02:18]** Já o CLinux é voltado para o ambiente corporativo. Ele é muito utilizado em Red Hat, em CentOS, em Fedora, em Oracle, Linux, enfim. Eu quero agora explicar como que esses dois funcionam. E é mais importante que a gente entenda o conceito por trás, como que ele vai funcionar. Porque aí você vai saber se ele é aplicado e você vai ver os detalhes. Vamos começar com o AppArmor. Ele é parecido um pouco com o SecComp. Então, quando o container vai acessar um arquivo, uma pasta, vai tentar fazer uma chamada de syscall, tem ali no Linux um profile. E esse profile está associado com esse container. Então, ele vai verificar o PF, verificar se a syscall é autorizada, baseada nesse perfil. Então, se é permitido ou não, ele dá OK ou bloqueia o acesso.

**[03:14]** Então aqui nós temos um exemplo de um perfil, você cria como se fosse esses arquivos do indinex, um pouco parecido com a sintaxe do indinex, dá um nome para o perfil e aí vai colocando as suas regras. Ah, pasta app, eu só permito leitura. Nego toda escrita em etc. Habilito rede. Então os processos vão poder usar o TCP. Mas aí eu posso descrever muito mais coisa. Nós podemos, por exemplo, habilitar outros protocolos com network, habilitar capabilities, negar capabilities. Então, isso aqui se torna muito mais eficiente para poder compartilhar dentro...

**[04:02]** de um contexto que você tem que fazer essas mesmas configurações para vários containers. No CL Linux você vai trabalhar de uma forma mais complexa. Primeiro nós temos que entender que processos e os recursos que nós temos dentro do sistema operacional tem o que é chamado de contexto. Então o container tem um contexto E os recursos, como estou tentando acessar alguma coisa, tem um contexto também. Então quando um processo do container tenta fazer a leitura de um arquivo, ele tenta executar alguma coisa, vai bater no CLinux. Então eu tenho uma política configurada, ele vai pegar contexto do container mais o processo e o contexto do que está sendo acessado. Então, ele vai verificar se tem alguma política de autorização de como que esse cara vai acessar esse recurso. E aí ele autoriza ou não. Aqui mais abaixo nós temos um exemplo de definição.

**[05:24]** Você pode colocar permissões em cima de arquivos, de rede, você pode falar que um container que esteja rodando sobre esse rótulo, ele pode fazer chamadas HTTP, ou ele pode apenas ler um arquivo, um certificado ou qualquer coisa do tipo. No Docker Compose, nós criamos o label dele, que é passado com o seu contexto. Então, aqui para o label eu passo esse container t, ou pode ser outros valores também. Enfim, eu vou deixar o tutorial se você quiser se interessar em ver mais detalhes sobre isso. O ponto é justamente que aqui eu consigo ter essa granularidade mais voltada para o nível de usuários. Nós conseguimos Até coloquei aqui também sobre o MAC Sobre cima do tarry access control, que faz parte da parte de autorização Que está mais próximo do que a gente conhece com o RBAC Nós conseguimos transcrever essas necessidades mais complexas, por isso que é mais usado em ambientes corporativos, que têm uma infraestrutura muito grande.

---

← [Seccomp](../m06-base-de-seguranca-em-containers-e/f405-m06-a08-seccomp.md) · [Conclusões sobre os recursos do Kernel do Linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a10-conclusoes-sobre-os-recursos-do-kernel-do-linux.md) →
