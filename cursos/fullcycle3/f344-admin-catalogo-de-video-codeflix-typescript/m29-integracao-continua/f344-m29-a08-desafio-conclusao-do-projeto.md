---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração Contínua"
aula: 8
titulo: "Desafio - Conclusão do projeto"
duracao: ""
status: material
conteudo_id: 12441
video_id: ""
temas: []
---

# Desafio - Conclusão do projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração Contínua](f344-m29-integracao-continua.md)

← [Montagem do CI com Gihtub Action parte 2](../m29-integracao-continua/f344-m29-a07-montagem-do-ci-com-gihtub-action-parte-2.md) · [Conclusões](../m30-conclusoes/f344-m30-a01-conclusoes.md) →

## Conteúdo do material

Nesta etapa final, você consolidará todo o conhecimento adquirido para completar a API. O foco é finalizar as entidades principais (Gênero e Vídeo), integrar a arquitetura orientada a eventos, implementar a segurança e automatizar o fluxo de entrega contínua (CI/CD).

**Tecnologias Obrigatórias**

- **Linguagem:** TypeScript
- **Mensageria:** RabbitMQ
- **DevOps:** GitHub Actions (CI/CD) & GitHub Packages
- **Segurança:** Autenticação

 

**Requisitos e Comportamento**

1. **Implementação de Domínio e API**

   - Finalizar toda a lógica de negócio para as entidades **Genre (Gênero)** e **Video (Vídeo)**.
   - Implementar os **Eventos de Domínio** necessários.
   - **Endpoints de Vídeo:**

      - Implementar a listagem de vídeos permitindo filtros simultâneos por **Categoria**, **Gênero** e **Cast Members**.
      - Implementar a exclusão (Soft Delete ou Hard Delete, conforme modelagem) de vídeos.
2. **Arquitetura e Infraestrutura**

   - **RabbitMQ:** Configurar a integração com o RabbitMQ para a publicação de mensagens/eventos.
   - **Autenticação:** Implementar a camada de autenticação para proteger os endpoints da API.
3. **CI/CD (Integração e Entrega Contínuas)** Você deve configurar um pipeline no GitHub Actions que realize os seguintes passos:

   - **CI (Continuous Integration):** Executar todos os testes automatizados do projeto. O pipeline só deve prosseguir se todos os testes passarem.
   - **CD (Continuous Delivery):** Após o sucesso dos testes, gerar a imagem Docker da aplicação e publicá-la no **GitHub Packages**.
4. **Qualidade**

- É fundamental que a suíte de testes esteja completa e que todos os testes sejam executados com êxito.

 

**Entregável**

- Link para o repositório público no GitHub contendo todo o código-fonte.
- O repositório deve demonstrar (na aba "Actions") que o fluxo de CI/CD foi executado com sucesso (Testes Passaram + Imagem Gerada).
- **Todo o código deve estar na branch main.**

---

← [Montagem do CI com Gihtub Action parte 2](../m29-integracao-continua/f344-m29-a07-montagem-do-ci-com-gihtub-action-parte-2.md) · [Conclusões](../m30-conclusoes/f344-m30-a01-conclusoes.md) →
