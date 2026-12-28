---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Iniciando com Kubernetes"
aula: 3
titulo: "Dica start Kind"
duracao: ""
status: material
conteudo_id: 12242
video_id: ""
temas: []
---

# Dica start Kind

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Iniciando com Kubernetes](f305-m02-iniciando-com-kubernetes.md)

← [Instalando Kind](../m02-iniciando-com-kubernetes/f305-m02-a02-instalando-kind.md) · [Criando primeiro cluster com Kind](../m02-iniciando-com-kubernetes/f305-m02-a04-criando-primeiro-cluster-com-kind.md) →

## Conteúdo

Olá Pessoal.

Uma dica importante quando trabalhamos com o kind é que quando desligamos nosso computador o container irá parar a execução, ao religar aquele container que foi criado estará em modo “standby”, para “startar” este container novamente vamos executar o comando: docker start <nome do container || id do container>. Com isso o container voltará a execução do local em que estava.

Como vimos anteriormente, para identificar o nome ou id do container, vamos executar o comando: docker ps -a.

Outros gerenciadores possuem um comando para realizar o “start” do container, mas no caso do kind os passos acima são necessários.

Bons estudos.

---

← [Instalando Kind](../m02-iniciando-com-kubernetes/f305-m02-a02-instalando-kind.md) · [Criando primeiro cluster com Kind](../m02-iniciando-com-kubernetes/f305-m02-a04-criando-primeiro-cluster-com-kind.md) →
