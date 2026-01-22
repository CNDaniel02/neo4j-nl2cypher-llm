<template>
  <div class="intelligent-knowledge-support">
    <div class="navbar">
      <div class="navbar-left">
        <span class="logo">Intelligent Knowledge Support</span>
      </div>
      <div class="navbar-center">
        <span class="nav-item">Search</span>
        <span class="nav-item">Recommendation</span>
        <span class="nav-item">Analysis</span>
        <span class="nav-item">Decision</span>
        <span class="nav-item active">Q&A</span>
      </div>
      <div class="navbar-right">
        <span class="user-dropdown">User 1 ▼</span>
      </div>
    </div>

    <div class="intelligent-qa">
      <h2 class="title">Intelligent Q&A</h2>
      <div class="content">
        <div v-for="(message, index) in conversation" :key="index" :class="['qa-row', message.type]">
          <template v-if="message.type === 'user'">
            <span class="user">User 1</span>
            <div class="message-content">{{ message.content }}</div>
          </template>
          <template v-else-if="message.type === 'system'">
            <div class="message-content">{{ message.content }}</div>
            <span class="system-label">System</span>
          </template>
        </div>
        <div class="qa-row">
          <span class="user">User 1</span>
          <input v-model="currentInput" class="borderless-input" placeholder="Input your question here" @keyup.enter="submitQuestion" />
        </div>
      </div>
      <div class="actions">
        <button class="action-button confirm" @click="submitQuestion">Confirm</button>
        <button class="action-button refresh" @click="refreshConversation">Refresh</button>
        <select v-model="selectedLLM" class="llm-select">
          <option value="kimi">kimi</option>
          <option value="deepseek">deepseek</option>
        </select>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'IntelligentQA',
  data() {
    return {
      conversation: [],
      currentInput: '',
      selectedLLM: 'kimi'
    }
  },
  methods: {
    async submitQuestion() {
      if (!this.currentInput.trim()) return;

      this.conversation.push({ type: 'user', content: this.currentInput });

      try {
        const response = await this.$axios.get("/question",{
        params:{
           "question":this.currentInput,
           "llm":this.selectedLLM
        }
      }).then((res)=>{
        let result = res.data.result;
        this.conversation.push({ type: 'system', content: result });

      })
      } catch (error) {
        console.error('Error fetching response:', error);
      }

      this.currentInput = '';
    },
    refreshConversation() {
      this.conversation = [];
      this.currentInput = '';
    },
    simulateApiCall(question) {
      return new Promise((resolve) => {
        setTimeout(() => {
          resolve(`Response to: ${question}`);
        }, 1000);
      });
    }
  }
}
</script>

<style scoped>
.intelligent-knowledge-support {
  font-family: Arial, sans-serif;
}

.navbar {
  background-color: #333;
  color: white;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 20px;
}

.logo {
  color: #4fc3f7;
  font-size: 18px;
}

.navbar-center {
  display: flex;
}

.nav-item {
  margin: 0 15px;
  cursor: pointer;
  color: #8bc34a;
}

.nav-item.active {
  color: #4fc3f7;
}

.user-dropdown {
  cursor: pointer;
}

.intelligent-qa {
  background-color: #f0f8ff;
  padding: 20px;
  border-radius: 5px;
  box-shadow: 0 2px 5px rgba(0,0,0,0.1);
  margin-top: 20px;
}

.title {
  font-size: 24px;
  margin-bottom: 20px;
  text-align: center;
}

.content {
  margin-bottom: 20px;
}

.qa-row {
  display: flex;
  align-items: flex-start;
  margin-bottom: 10px;
}

.qa-row.user {
  justify-content: flex-start;
}

.qa-row.system {
  justify-content: flex-end;
}

.user {
  color: #4a90e2;
  font-weight: bold;

  margin-right: 10px;
  flex-shrink: 0;
}

.system-label {
  color: #4caf50;
  font-weight: bold;
  margin-left: 10px;
  flex-shrink: 0;
}

.message-content {
  background-color: white;
  padding: 10px;
  border-radius: 5px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  max-width: 80%;
  word-wrap: break-word;
}

.borderless-input {
  flex-grow: 1;
  border: none;
  outline: none;
  font-size: 16px;
  background-color: white;
  padding: 10px;
  border-radius: 5px;
  width: calc(100% - 80px);
  max-width: 80%;
}

.actions {
  display: flex;
  justify-content: flex-end;
  align-items: center;
}

.action-button {
  padding: 5px 15px;
  margin-left: 10px;
  background-color: #4a90e2;
  color: white;
  border: none;
  border-radius: 3px;
  cursor: pointer;
}

.action-button:hover {
  background-color: #3a7bd5;
}

.action-button.refresh {
  background-color: #f0f0f0;
  color: #333;
}

.action-button.refresh:hover {
  background-color: #e0e0e0;
}

.llm-select {
  margin-left: 10px;
  padding: 5px;
  border: 1px solid #ccc;
  border-radius: 3px;
}
</style>