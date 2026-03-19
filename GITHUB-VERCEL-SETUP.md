# 📚 Guia Completo: GitHub → Vercel

## 📍 Onde Estão os Arquivos

Todos os arquivos do seu projeto estão em:
```
C:\Users\hmmoraes\Downloads\lottery-analytics-hcc---morais (7)\
```

## 🔧 Pre-requisitos

Antes de começar, instale:

1. **Git** (Windows)
   - Acesse: https://git-scm.com/download/win
   - Instale a versão mais recente
   - Após instalar, abra PowerShell e confirme:
   ```powershell
   git --version
   ```

2. **Node.js** (Windows)
   - Acesse: https://nodejs.org/
   - Escolha LTS (versão recomendada)
   - Instale e confirme:
   ```powershell
   node --version
   npm --version
   ```

---

## 📋 Passo a Passo Completo

### **PASSO 1: Criar Repositório no GitHub**

1. Acesse https://github.com/login
   - Se não tiver conta, crie em https://github.com/signup

2. Após fazer login, clique no **+** (canto superior direito)

3. Selecione **New repository**

4. Preencha:
   ```
   Repository name: lottery-analytics-hcc
   Description: Lottery Analytics with Quantum Prediction - AI powered
   Visibility: Public (para Vercel acessar)
   ✓ Add a README file
   ```

5. Clique **Create repository**

6. Na página do repositório, copie a URL:
   ```
   https://github.com/seu-usuario/lottery-analytics-hcc.git
   ```

---

### **PASSO 2: Clonar o Repositório Vazio Localmente**

Abra **PowerShell** e execute:

```powershell
# Navegue para Downloads
cd Downloads

# Clone o repositório vazio
git clone https://github.com/seu-usuario/lottery-analytics-hcc.git

# Entre no diretório
cd lottery-analytics-hcc
```

---

### **PASSO 3: Copiar Arquivos do Projeto**

**Opção A: Explorer (Mais Fácil)**

1. Abra Explorer (Windows + E)
2. Navegue até:
   ```
   C:\Users\hmmoraes\Downloads\lottery-analytics-hcc---morais (7)\
   ```
3. Selecione **TODOS** os arquivos (Ctrl + A)
4. Copie (Ctrl + C)
5. Navegue até:
   ```
   C:\Users\hmmoraes\Downloads\lottery-analytics-hcc\
   ```
6. Cole (Ctrl + V)
7. **Responda "Sim" se pedir confirmação**

**Opção B: PowerShell (Para Avançados)**

```powershell
# Do diretório do novo repositório
$origem = "C:\Users\hmmoraes\Downloads\lottery-analytics-hcc---morais (7)"
$destino = "C:\Users\hmmoraes\Downloads\lottery-analytics-hcc"

# Copiar todos os arquivos
Copy-Item "$origem\*" -Destination "$destino" -Recurse -Force

# Confirmar
Get-ChildItem $destino
```

---

### **PASSO 4: Configurar Git Localmente**

```powershell
# Dentro do diretório do repositório
cd C:\Users\hmmoraes\Downloads\lottery-analytics-hcc

# Configurar nome e email (use dados do GitHub)
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@github.com"

# Verificar
git config --list
```

---

### **PASSO 5: Enviar Arquivos para GitHub**

```powershell
# Dentro do diretório do repositório

# 1. Ver status
git status

# 2. Adicionar todos os arquivos
git add .

# 3. Confirmar (commit)
git commit -m "Initial commit - Complete Lottery Analytics Project"

# 4. Enviar para GitHub
git push origin main
```

**Se pedir autenticação:**
- Use seu **token do GitHub** como senha
- Gere em: https://github.com/settings/tokens

---

### **PASSO 6: Conectar ao Vercel**

1. Acesse https://vercel.com/login
   - Se não tiver conta, crie em https://vercel.com/signup

2. Clique **Add New** → **Project**

3. Selecione **Import Git Repository**

4. Procure por `lottery-analytics-hcc` e clique **Import**

5. **Preencha as configurações:**
   ```
   Project Name: lottery-analytics-hcc
   Framework Preset: Vite (detectado automaticamente)
   Root Directory: ./
   Build Command: npm run build (padrão)
   Output Directory: dist (padrão)
   ```

6. **Configure Variáveis de Ambiente:**
   Clique em **Environment Variables** e adicione:
   ```
   GEMINI_API_KEY = sua-chave-aqui
   NODE_ENV = production
   DISABLE_HMR = true
   ```

7. Clique **Deploy**

8. **Aguarde o build completar** (leva ~2-5 minutos)

---

## ✅ Pronto! 

Sua aplicação estará disponível em:
```
https://lottery-analytics-hcc.vercel.app
```

---

## 📊 Visualizar Status do Deploy

### No GitHub:
- Vá para seu repositório
- Clique na aba **Actions**
- Veja o histórico de commits

### No Vercel:
- Dashboard: https://vercel.com/dashboard
- Clique no seu projeto
- Veja deployments e logs em tempo real

---

## 🔄 Para Fazer Atualizações Depois

```powershell
# 1. Faça mudanças nos arquivos

# 2. No PowerShell (dentro do projeto)
git add .
git commit -m "Descrição da mudança"
git push origin main

# 3. Vercel detecta automaticamente e faz redeploy
```

---

## 🆘 Problemas Comuns

### ❌ "git: comando não encontrado"
**Solução**: Reinstale Git e reinicie PowerShell

### ❌ "npm: comando não encontrado"
**Solução**: Reinstale Node.js e reinicie PowerShell

### ❌ "GEMINI_API_KEY undefined"
**Solução**: Adicione no Vercel Dashboard → Settings → Environment Variables

### ❌ "Build failed"
**Solução**: 
1. Verifique logs no Vercel
2. Execute localmente: `npm run build`
3. Procure por erros na saída

### ❌ "Authentication failed"
**Solução**: 
1. Gere token: https://github.com/settings/tokens
2. Use como senha quando Git pedir autenticação

---

## 📱 Acessar de Qualquer Lugar

Após deploy bem-sucedido:

**URL da Aplicação:**
```
https://lottery-analytics-hcc.vercel.app
```

**Pode acessar de:**
- ✅ Qualquer navegador
- ✅ Qualquer dispositivo (celular, tablet, PC)
- ✅ De qualquer lugar com internet

---

## 🎯 Arquitetura Final

```
GitHub Repository (seu-usuario/lottery-analytics-hcc)
        ↓
   git push origin main
        ↓
Vercel (automatic deployment)
        ↓
https://lottery-analytics-hcc.vercel.app ← Acessível de qualquer lugar!
```

---

## 📚 Links Úteis

| Recurso | Link |
|---------|------|
| Git Download | https://git-scm.com/download/win |
| Node.js Download | https://nodejs.org/ |
| GitHub | https://github.com |
| GitHub Token | https://github.com/settings/tokens |
| Vercel | https://vercel.com |
| Vercel Docs | https://vercel.com/docs |

---

**Pronto para começar? Siga os passos acima!** 🚀
