/**
 * Aplicação de To-Do List com Local Storage
 * Funcionalidades: Adicionar, editar, deletar, marcar como concluída, filtros, exportar/importar
 */

class TodoApp {
    constructor() {
        this.tasks = [];
        this.currentFilter = 'all';
        this.editingId = null;

        this.init();
    }

    /**
     * Inicializa a aplicação
     */
    init() {
        this.loadFromStorage();
        this.setupEventListeners();
        this.render();
    }

    /**
     * Configura os event listeners
     */
    setupEventListeners() {
        // Input e botão de adicionar
        document.getElementById('taskInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.addTask();
        });
        document.getElementById('addBtn').addEventListener('click', () => this.addTask());

        // Filtros
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.setFilter(e.target.dataset.filter));
        });

        // Ações
        document.getElementById('clearCompleted').addEventListener('click', () => this.clearCompleted());
        document.getElementById('exportBtn').addEventListener('click', () => this.exportTasks());
        document.getElementById('importBtn').addEventListener('click', () => {
            document.getElementById('fileInput').click();
        });
        document.getElementById('fileInput').addEventListener('change', (e) => this.importTasks(e));
        document.getElementById('clearAll').addEventListener('click', () => this.clearAll());
    }

    /**
     * Adiciona uma nova tarefa
     */
    addTask() {
        const input = document.getElementById('taskInput');
        const text = input.value.trim();

        if (text === '') {
            alert('Por favor, digite uma tarefa!');
            return;
        }

        if (text.length > 200) {
            alert('Tarefa muito longa (máximo 200 caracteres)');
            return;
        }

        const task = {
            id: Date.now(),
            text: text,
            completed: false,
            createdAt: new Date().toISOString(),
        };

        this.tasks.push(task);
        this.saveToStorage();
        input.value = '';
        input.focus();
        this.render();
    }

    /**
     * Marca uma tarefa como concluída/não concluída
     */
    toggleTask(id) {
        const task = this.tasks.find(t => t.id === id);
        if (task) {
            task.completed = !task.completed;
            this.saveToStorage();
            this.render();
        }
    }

    /**
     * Deleta uma tarefa
     */
    deleteTask(id) {
        if (confirm('Tem certeza que deseja deletar esta tarefa?')) {
            this.tasks = this.tasks.filter(t => t.id !== id);
            this.saveToStorage();
            this.render();
        }
    }

    /**
     * Abre modal para editar tarefa
     */
    editTask(id) {
        const task = this.tasks.find(t => t.id === id);
        if (!task) return;

        this.editingId = id;
        const newText = prompt('Edite a tarefa:', task.text);

        if (newText !== null && newText.trim() !== '') {
            if (newText.trim().length > 200) {
                alert('Tarefa muito longa (máximo 200 caracteres)');
                return;
            }
            task.text = newText.trim();
            this.saveToStorage();
            this.render();
        }
        this.editingId = null;
    }

    /**
     * Define o filtro de tarefas
     */
    setFilter(filter) {
        this.currentFilter = filter;

        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.classList.remove('active');
        });
        document.querySelector(`[data-filter="${filter}"]`).classList.add('active');

        this.render();
    }

    /**
     * Retorna tarefas filtradas
     */
    getFilteredTasks() {
        switch (this.currentFilter) {
            case 'active':
                return this.tasks.filter(t => !t.completed);
            case 'completed':
                return this.tasks.filter(t => t.completed);
            default:
                return this.tasks;
        }
    }

    /**
     * Limpa tarefas concluídas
     */
    clearCompleted() {
        if (this.tasks.some(t => t.completed)) {
            if (confirm('Tem certeza que deseja deletar todas as tarefas concluídas?')) {
                this.tasks = this.tasks.filter(t => !t.completed);
                this.saveToStorage();
                this.render();
            }
        } else {
            alert('Nenhuma tarefa concluída para deletar!');
        }
    }

    /**
     * Limpa todas as tarefas
     */
    clearAll() {
        if (this.tasks.length === 0) {
            alert('Nenhuma tarefa para deletar!');
            return;
        }

        if (confirm('Tem certeza que deseja DELETAR TUDO? Esta ação não pode ser desfeita!')) {
            this.tasks = [];
            this.saveToStorage();
            this.render();
        }
    }

    /**
     * Exporta tarefas para JSON
     */
    exportTasks() {
        if (this.tasks.length === 0) {
            alert('Nenhuma tarefa para exportar!');
            return;
        }

        const dataStr = JSON.stringify(this.tasks, null, 2);
        const dataBlob = new Blob([dataStr], { type: 'application/json' });
        const url = URL.createObjectURL(dataBlob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `tarefas-${new Date().getTime()}.json`;
        link.click();
        URL.revokeObjectURL(url);
    }

    /**
     * Importa tarefas de JSON
     */
    importTasks(event) {
        const file = event.target.files[0];
        if (!file) return;

        const reader = new FileReader();
        reader.onload = (e) => {
            try {
                const importedTasks = JSON.parse(e.target.result);

                if (!Array.isArray(importedTasks)) {
                    throw new Error('Formato inválido');
                }

                if (confirm('Deseja SUBSTITUIR todas as tarefas pelas importadas?')) {
                    this.tasks = importedTasks;
                } else {
                    this.tasks = [...this.tasks, ...importedTasks];
                }

                this.saveToStorage();
                this.render();
                alert('Tarefas importadas com sucesso!');
            } catch (error) {
                alert('Erro ao importar arquivo: ' + error.message);
            }
        };
        reader.readAsText(file);
    }

    /**
     * Atualiza as estatísticas
     */
    updateStats() {
        const total = this.tasks.length;
        const completed = this.tasks.filter(t => t.completed).length;
        const active = total - completed;

        document.getElementById('totalTasks').textContent = total;
        document.getElementById('activeTasks').textContent = active;
        document.getElementById('completedTasks').textContent = completed;
    }

    /**
     * Renderiza a lista de tarefas
     */
    render() {
        const taskList = document.getElementById('taskList');
        const emptyState = document.getElementById('emptyState');
        const filteredTasks = this.getFilteredTasks();

        // Limpar lista
        taskList.innerHTML = '';

        if (filteredTasks.length === 0) {
            emptyState.classList.add('show');
        } else {
            emptyState.classList.remove('show');

            filteredTasks.forEach(task => {
                const taskEl = document.createElement('div');
                taskEl.className = `task-item ${task.completed ? 'completed' : ''}`;
                taskEl.innerHTML = `
                    <input 
                        type="checkbox" 
                        class="task-checkbox" 
                        ${task.completed ? 'checked' : ''}
                        onchange="app.toggleTask(${task.id})"
                    >
                    <span class="task-text">${this.escapeHtml(task.text)}</span>
                    <div class="task-actions">
                        <button class="task-btn edit" onclick="app.editTask(${task.id})" title="Editar">✏️</button>
                        <button class="task-btn delete" onclick="app.deleteTask(${task.id})" title="Deletar">🗑️</button>
                    </div>
                `;
                taskList.appendChild(taskEl);
            });
        }

        this.updateStats();
    }

    /**
     * Escapa caracteres HTML
     */
    escapeHtml(text) {
        const map = {
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#039;'
        };
        return text.replace(/[&<>"']/g, m => map[m]);
    }

    /**
     * Salva tarefas no Local Storage
     */
    saveToStorage() {
        try {
            localStorage.setItem('todoTasks', JSON.stringify(this.tasks));
        } catch (error) {
            console.error('Erro ao salvar no Local Storage:', error);
        }
    }

    /**
     * Carrega tarefas do Local Storage
     */
    loadFromStorage() {
        try {
            const stored = localStorage.getItem('todoTasks');
            if (stored) {
                this.tasks = JSON.parse(stored);
            }
        } catch (error) {
            console.error('Erro ao carregar do Local Storage:', error);
            this.tasks = [];
        }
    }
}

// Inicializa a aplicação
let app;
document.addEventListener('DOMContentLoaded', () => {
    app = new TodoApp();
});
