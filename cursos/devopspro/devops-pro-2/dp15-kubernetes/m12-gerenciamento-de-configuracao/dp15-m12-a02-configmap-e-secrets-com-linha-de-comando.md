---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciamento de Configuração"
aula: 2
titulo: "ConfigMap e Secrets com linha de comando"
duracao: "05:02"
status: transcrita
conteudo_id: 114
video_id: "473f66b2-1477-4967-b9e4-cc6d2764a68e"
temas: []
---

# ConfigMap e Secrets com linha de comando

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciamento de Configuração](dp15-m12-gerenciamento-de-configuracao.md)

← [ConfigMap e Secret](../m12-gerenciamento-de-configuracao/dp15-m12-a01-configmap-e-secret.md) · [Utilizando o Azure Container Registry como repositório privado no Kubernetes](../m13-trabalhando-com-repositorios-privados/dp15-m13-a01-utilizando-o-azure-container-registry-como.md) →

## Transcrição

**[00:00]** Também é possível, assim como no deployment, criar os seus config maps e secrets com linha de comando. No caso do config map do secret, ele é até um pouquinho mais utilizado, porque é possível criar os secrets e os config maps com arquivos, utilizar arquivos como base. Então, para meter os .yaml, certificado de HTTPS, certificado TLS para poder utilizar o HTTPS. É muito comum criar um secret para esses arquivos. Então ele passa a ser bem mais utilizado no dia a dia do que o próprio comando para criar deployments, para criar replica set e por aí vai. Vamos dar uma olhada em como eu faço isso.

**[00:46]** Eu posso criar o meu config map e o meu secret através de arquivos ou até colocando a chave valor diretamente. E para isso eu tenho duas flags para diferenciar. Então eu tenho aqui, cubectl, create, config map coloco aqui é literal config map e aqui eu consigo utilizar botar aqui por exemplo mongo host igual a mongo service aqui criou só que aqui eu utilizei o literal que é chave valor se eu vier aqui agora kubectl get config map aqui foi literal que eu criei o outro é o que tá criado com yaml kubectl describe config map tá aqui ó o valor mongo host e o mongo service posso fazer isso também com arquivo aqui ó meu caso aqui from file prometheus.yml e já criou baseado nesse arquivo prometeu de emo, kubectl yes config map, aqui ó, kubectl describe config map, aqui ó,

**[03:00]** eu tenho a minha chave é o prometeus.yaml, que é o nome do arquivo, e aqui o conteúdo do meu arquivo. Então, eu posso utilizar o config map para armazenar arquivos de configuração e pegar esse dado e transformar num arquivo dentro do pod que a gente vai ver logo aí na frente. E com o secret é a mesma coisa. logo aí na frente e com o secret a mesma coisa que o kubectl create secret generic literal mongopwd mongopwd criou, clubectl get secret está aqui, meu secret criado dá uma olhada, clubectl describe secret tá aqui ó e não, peguei aqui o errado peguei o que a gente criou no emu, literal secret tá aqui ó e pra criar via arquivo mesma coisa cubctl create secret generic from file password.txt criado também

**[05:02]** aqui ó então é assim que a gente utiliza o secret por linha de comando

---

← [ConfigMap e Secret](../m12-gerenciamento-de-configuracao/dp15-m12-a01-configmap-e-secret.md) · [Utilizando o Azure Container Registry como repositório privado no Kubernetes](../m13-trabalhando-com-repositorios-privados/dp15-m13-a01-utilizando-o-azure-container-registry-como.md) →
