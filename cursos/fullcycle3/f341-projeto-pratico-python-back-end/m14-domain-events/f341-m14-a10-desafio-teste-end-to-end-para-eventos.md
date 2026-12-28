---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Domain Events"
aula: 10
titulo: "Desafio: Teste End-to-End para Eventos"
duracao: ""
status: material
conteudo_id: 12878
video_id: ""
temas: []
---

# Desafio: Teste End-to-End para Eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Domain Events](f341-m14-domain-events.md)

← [Teste manual do sistema](../m14-domain-events/f341-m14-a09-teste-manual-do-sistema.md) · [Configurando o Keycloak](../m15-autenticacao/f341-m15-a01-configurando-o-keycloak.md) →

## Conteúdo do material

Neste desafio, você deve implementar um **Teste End-to-End (E2E)** que valide o fluxo completo de processamento de vídeos, desde a criação das entidades até a confirmação do status de processamento via mensageria (RabbitMQ).

 

**Cenário do Teste **

O teste deve executar automatizadamente os seguintes passos:

1. **Setup de Entidades:** Criar instâncias de Category, Genre e CastMember utilizando suas respectivas APIs.
2. **Criação do Vídeo:** Criar um Video utilizando a API de vídeos.
3. **Upload:** Realizar o upload de uma mídia utilizando a API correspondente.
4. **Processamento de Evento:** Publicar um evento na fila videos.converted para simular o retorno do transcoder.
5. **Validação:** Verificar se o status do video.video (AudioVideoMedia) foi atualizado para MediaStatus.COMPLETED.

- Dica: Você pode verificar isso via API (caso já tenha o endpoint de detalhes do vídeo) ou fazendo uma consulta direta ao banco de dados.

 

**Infraestrutura e Execução**

Para que o teste funcione, você precisará dos serviços de mensageria rodando.

 

**i. Inicializar o RabbitMQ Server:**

```
docker run -d --hostname rabbitmq --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:3-management
```

**ii. Inicializar o Consumer:**

```
python manage.py startconsumer
```

 

**Envio da Mensagem**

Utilize o código de exemplo fornecido no material de apoio para enviar a mensagem para a fila videos.converted.

- **Atenção:** Lembre-se de atualizar o payload da mensagem de exemplo com o **ID do Video Entity** que você criou no passo 2 do teste.

**Material de Apoio**

[https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/referencias/Desafio:%20Teste%20end-to-end%20para%20eventos.md](https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/referencias/Desafio:%20Teste%20end-to-end%20para%20eventos.md)

 

**Dependências**

Não se esqueça de adicionar (ou atualizar) no seu projeto o arquivo requirements.txt listando todas as dependências do seu projeto Python. Esse arquivo é essencial para que o pip instale as bibliotecas necessárias para o funcionamento correto da aplicação.

 

**Entregável**

- Link para o repositório público no GitHub (ou GitLab/Bitbucket).
- O repositório deve conter o código-fonte, o teste E2E implementado e o arquivo requirements.txt.
- **Todo o código deve estar na branch main.**

---

← [Teste manual do sistema](../m14-domain-events/f341-m14-a09-teste-manual-do-sistema.md) · [Configurando o Keycloak](../m15-autenticacao/f341-m15-a01-configurando-o-keycloak.md) →
