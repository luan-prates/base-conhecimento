---
tipo: material
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "Airflow na Prática"
aula: 4
titulo: "Docker Desktop"
duracao: ""
status: material
conteudo_id: 69785
video_id: ""
temas: []
---

# Docker Desktop

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [Airflow na Prática](da19-m01-airflow-na-pratica.md)

← [Máquina Virtual](../m01-airflow-na-pratica/da19-m01-a03-maquina-virtual.md) · [Executando Airflow pela Primeira Vez](../m01-airflow-na-pratica/da19-m01-a05-executando-airflow-pela-primeira-vez.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Conteúdo

Seja bem-vindo à aula prática de Docker Desktop para Windows! Neste guia visual, você descobrirá — passo a passo — como instalar o Docker Desktop de maneira simples. Este tutorial é perfeito para iniciantes, desenvolvedores ou qualquer pessoa interessada em executar containers localmente. Ele abrange desde o download até a execução do primeiro hello-world, incluindo a configuração recomendada com WSL 2 e soluções para os erros mais frequentes. Ao término, você contará com um ambiente Docker totalmente funcional e preparado para os seus projetos. Podemos iniciar?

#### Passo 1: Baixar o Instalador

1. Acesse o site oficial: [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)
2. Clique em **“Download for Windows”**
3. O arquivo baixado será algo como: `Docker Desktop Installer.exe`

#### Passo 2: Executar o Instalador

1. **Clique duas vezes** no arquivo baixado (`Docker Desktop Installer.exe`)
2. O Windows pode pedir permissão de administrador → Clique em **“Sim”**

---

#### Passo 3: Tela de Configuração (Configuration)![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/01_configuration.png)

##### Opções recomendadas:

| Opção | Recomendação | Explicação |
|---|---|---|
| **Use WSL 2 instead of Hyper-V** | ✅ **Marcado** | Mais leve, rápido e recomendado pela Docker |
| **Allow Windows Containers** | ☐ **Desmarcado** | Só marque se precisar rodar containers do Windows |
| **Add shortcut to desktop** | ✅ **Marcado** | Facilita o acesso |

> Clique em **OK** para continuar.

---

#### Passo 4: Processo de Instalação

Aguarde enquanto os arquivos são descompactados e instalados:![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/02_unpacking_files.png)

- Pode levar de **2 a 10 minutos**, dependendo do PC.
- Uma barra de progresso verde aparece na parte inferior.

---

#### Passo 5: Instalação Concluída![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/03_instalation_succeeded.png)

- Mensagem: **“Installation succeeded”**
- Clique em **Close**

---

#### Passo 6: Aceitar Termos de Serviço![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/04_license.png)

- Para uso **pessoal ou em pequenas empresas**, clique em **Accept**
- Empresas grandes (>250 funcionários ou >$10M faturamento) precisam de plano pago.

---

#### Passo 7: Reiniciar o PC

- Reinicie o PC para garantir que todas as componentes do Docker Desktop sejam carregadas.

#### Passo 8: Primeira Execução – Tela de Boas-vindas![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/05_welcome-1024x581.png)

- Após o PC reiniciar, abra o **Docker Desktop**

##### Opções:

- **Sign up** → Criar conta (opcional)
- **Sign in** → Entrar com conta existente
- **Continue without signing in** → **RECOMENDADO para uso local**

> Clique em **“Continue without signing in”**

---

#### Passo 9: Iniciando o Docker Engine![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/06_starting_docker_engine-1024x581.png)

- O ícone do Docker aparece na barra de tarefas (baleia no lado esquerdo/inferior)
- Leva alguns segundos para o Docker Engine iniciar.
- Status muda para: **“Engine running”** (Engine funcionando).

---

#### Passo 10: Verificar se Está Funcionando

1. Vá na aba **Containers**
2. Você verá que ainda não tem nenhum container.
3. Execute o comando abaixo utilizando o Prompt de Comando do Windows.

```
docker run hello-world
```

A saída esperada é:

```
Hello from Docker!
This message shows that your installation appears to be working correctly.
```

1. Vá novamente na aba **Containers**: agora existe um container que usa a imagem `hello-world`.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/08_containers-1024x581.png)

> Isso significa que a instalação foi 100% bem-sucedida!

O imagem `hello-world` está listada na aba **Images**:![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/09_images-1024x581.png)

---

#### Solução de Problemas: Erro ao Iniciar o Docker Desktop![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/10_error-1024x580.png)

##### Causa 1: **Virtualização desativada na BIOS**

###### Por que isso acontece?

O Docker Desktop (com WSL 2) depende da **tecnologia de virtualização do processador** (Intel VT-x ou AMD-V).
Se ela estiver **desativada na BIOS/UEFI**, o Windows não consegue criar ambientes isolados para rodar containers Linux.

> Sem virtualização → WSL 2 não inicia → Docker não funciona.

###### Solução:

1. Reinicie o computador
2. Entre na **BIOS/UEFI** (teclas comuns: `F2`, `F10`, `Del`, `Esc`)
3. Procure por:

- `Intel Virtualization Technology` (ou `VT-x`)
- `AMD-V` / `SVM Mode`

1. **Habilite** a opção
2. Salve e saia (`F10` → `Yes`)
3. Reinicie e tente abrir o Docker novamente

---

##### Causa 2: **Hypervisor bloqueado pelo Windows (hypervisorlaunchtype)**

###### Por que isso acontece?

O Windows controla o **hypervisor** (plataforma de virtualização) com a configuração `hypervisorlaunchtype`.
Por padrão, ele pode estar **desativado** ou **em conflito** com outros drivers de kernel.

> Se `hypervisorlaunchtype` estiver `off`, o Hyper-V e o WSL 2 **não iniciam**.

###### Solução:

Abra o **Prompt de Comando como Administrador** e execute:

```
bcdedit /set hypervisorlaunchtype auto
```

---

← [Máquina Virtual](../m01-airflow-na-pratica/da19-m01-a03-maquina-virtual.md) · [Executando Airflow pela Primeira Vez](../m01-airflow-na-pratica/da19-m01-a05-executando-airflow-pela-primeira-vez.md) →
