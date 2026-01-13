// AI Counselor - Web Interface JavaScript

class AICounselorApp {
    constructor() {
        this.messagesContainer = document.getElementById('messagesContainer');
        this.messageInput = document.getElementById('messageInput');
        this.sendBtn = document.getElementById('sendBtn');
        this.modeSelect = document.getElementById('modeSelect');
        this.modeDescription = document.getElementById('modeDescription');
        this.clearBtn = document.getElementById('clearBtn');
        this.crisisBtn = document.getElementById('crisisBtn');
        this.logoutBtn = document.getElementById('logoutBtn');
        this.crisisModal = document.getElementById('crisisModal');
        this.closeBtn = document.querySelector('.close-btn');
        this.typingIndicator = document.getElementById('typingIndicator');
        this.crisisResources = document.getElementById('crisisResources');
        
        this.currentMode = 'supportive';
        this.isLoading = false;
        
        this.init();
    }
    
    async init() {
        // Event listeners
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keydown', (e) => this.handleKeyDown(e));
        this.modeSelect.addEventListener('change', () => this.changeMode());
        this.clearBtn.addEventListener('click', () => this.clearConversation());
        this.crisisBtn.addEventListener('click', () => this.showCrisisModal());
        this.logoutBtn.addEventListener('click', () => this.logout());
        this.closeBtn.addEventListener('click', () => this.hideCrisisModal());

        // Close modal on outside click
        window.addEventListener('click', (e) => {
            if (e.target === this.crisisModal) {
                this.hideCrisisModal();
            }
        });

        // Load conversation history
        await this.loadConversation();

        // Load crisis resources
        this.loadCrisisResources();

        // Focus on input
        this.messageInput.focus();
    }

    async loadConversation() {
        try {
            const response = await fetch('/api/conversation');
            if (!response.ok) {
                // If not authenticated, redirect to login
                if (response.status === 401) {
                    window.location.href = '/login';
                    return;
                }
                throw new Error('Failed to load conversation');
            }

            const data = await response.json();

            if (data.messages && data.messages.length > 0) {
                // Load existing messages
                data.messages.forEach(msg => {
                    this.addMessage(msg.content, msg.role);
                });
            } else {
                // No existing messages, get greeting
                await this.getGreeting();
            }
        } catch (error) {
            console.error('Error loading conversation:', error);
            // Fallback to greeting
            await this.getGreeting();
        }
    }

    async getGreeting() {
        try {
            const response = await fetch('/api/greet', { method: 'POST' });
            const data = await response.json();

            if (data.greeting) {
                this.addMessage(data.greeting, 'counselor');
            }
        } catch (error) {
            console.error('Error getting greeting:', error);
            // Fallback hardcoded greeting
            this.addMessage('Hello! I\'m here to listen and support you. Take your time, and share whatever you\'d like. 💚', 'counselor');
        }
    }
    
    handleKeyDown(e) {
        // Send on Enter (without Shift)
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            this.sendMessage();
        }
    }
    
    async sendMessage() {
        const message = this.messageInput.value.trim();
        
        if (!message || this.isLoading) return;
        
        // Add user message
        this.addMessage(message, 'user');
        this.messageInput.value = '';
        
        // Show typing indicator
        this.showTyping();
        this.isLoading = true;
        
        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    message: message,
                    mode: this.currentMode
                })
            });
            
            const data = await response.json();
            
            this.hideTyping();
            
            // Add counselor response
            this.addMessage(data.response, 'counselor', data.crisis_detected);
            
            // Update mode if changed
            if (data.mode !== this.currentMode) {
                this.currentMode = data.mode;
                this.modeSelect.value = data.mode;
            }
            
        } catch (error) {
            this.hideTyping();
            this.addMessage('I apologize, but I encountered an issue. Please try again.', 'counselor');
            console.error('Error sending message:', error);
        }
        
        this.isLoading = false;
        this.messageInput.focus();
    }
    
    addMessage(content, type, isCrisis = false) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type}-message ${isCrisis ? 'crisis-message' : ''}`;
        
        const avatar = type === 'user' ? '👤' : '💚';
        
        const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
        
        messageDiv.innerHTML = `
            <div class="message-avatar">${avatar}</div>
            <div class="message-content">
                <p>${this.escapeHtml(content)}</p>
                <span class="message-time">${time}</span>
            </div>
        `;
        
        this.messagesContainer.appendChild(messageDiv);
        this.scrollToBottom();
    }
    
    showTyping() {
        this.typingIndicator.classList.add('visible');
        this.sendBtn.disabled = true;
        this.scrollToBottom();
    }
    
    hideTyping() {
        this.typingIndicator.classList.remove('visible');
        this.sendBtn.disabled = false;
    }
    
    scrollToBottom() {
        this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
    }
    
    async changeMode() {
        const newMode = this.modeSelect.value;
        
        if (newMode === this.currentMode) {
            this.modeDescription.textContent = this.getModeDescription(newMode);
            return;
        }
        
        try {
            const response = await fetch('/api/mode', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ mode: newMode })
            });
            
            const data = await response.json();
            
            if (data.success) {
                this.currentMode = newMode;
                this.modeDescription.textContent = this.getModeDescription(newMode);
                
                // Add system message about mode change
                this.addMessage(`Switched to ${data.mode_name} mode. How can I support you?`, 'counselor');
            }
        } catch (error) {
            console.error('Error changing mode:', error);
        }
    }
    
    getModeDescription(mode) {
        const descriptions = {
            'supportive': 'A compassionate presence for when you need to talk',
            'venting': 'A safe space to release emotions without judgment',
            'guided': 'Practical guidance and coping strategies',
            'mindfulness': 'Guided relaxation and mindfulness exercises',
            'checkin': 'A gentle daily mood and wellness check'
        };
        return descriptions[mode] || '';
    }
    
    async clearConversation() {
        if (!confirm('Start a new conversation? Current chat history will be cleared.')) {
            return;
        }
        
        try {
            const response = await fetch('/api/clear', { method: 'POST' });
            const data = await response.json();
            
            if (data.success) {
                // Clear UI
                this.messagesContainer.innerHTML = `
                    <div class="message counselor-message">
                        <div class="message-avatar">💚</div>
                        <div class="message-content">
                            <p>Hello! I'm here to listen and support you. Take your time, and share whatever you'd like. 💚</p>
                            <span class="message-time"></span>
                        </div>
                    </div>
                `;
            }
        } catch (error) {
            console.error('Error clearing conversation:', error);
        }
    }
    
    async loadCrisisResources() {
        try {
            const response = await fetch('/api/crisis');
            const data = await response.json();
            
            let resourcesHtml = '';
            for (const [key, value] of Object.entries(data.resources)) {
                const label = key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
                resourcesHtml += `<p><strong>${label}:</strong> ${value}</p>`;
            }
            
            this.crisisResources.innerHTML = resourcesHtml;
        } catch (error) {
            console.error('Error loading crisis resources:', error);
            this.crisisResources.innerHTML = '<p>Unable to load resources. Please call 988 for immediate help.</p>';
        }
    }
    
    showCrisisModal() {
        this.crisisModal.classList.add('active');
    }
    
    hideCrisisModal() {
        this.crisisModal.classList.remove('active');
    }
    
    async logout() {
        if (!confirm('Are you sure you want to logout?')) {
            return;
        }
        
        try {
            const response = await fetch('/api/logout', { method: 'POST' });
            const data = await response.json();
            
            if (data.success) {
                // Redirect to login page
                window.location.href = data.redirect;
            }
        } catch (error) {
            console.error('Error logging out:', error);
            // Fallback: redirect to login anyway
            window.location.href = '/login';
        }
    }
    
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML.replace(/\n/g, '<br>');
    }
}

// Initialize app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new AICounselorApp();
});

