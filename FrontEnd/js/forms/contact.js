// ========== VALIDAÇÃO DO FORMULÁRIO DE CONTATO ==========
document.addEventListener('DOMContentLoaded', function() {
    const contactForm = document.getElementById('contactForm');

    if (!contactForm) {
        return;
    }

    const fields = {
        name: document.getElementById('name'),
        email: document.getElementById('email'),
        subject: document.getElementById('subject'),
        message: document.getElementById('message')
    };

    const errors = {
        name: document.getElementById('nameError'),
        email: document.getElementById('emailError'),
        subject: document.getElementById('subjectError'),
        message: document.getElementById('messageError')
    };

    const feedback = document.getElementById('formFeedback');

    // Mensagens de validação nativa com tom temático da missão.
    const customMessages = {
        name: 'Identificação obrigatória, Comandante.',
        email: 'Insira um e-mail válido para comunicação com a base.',
        subject: 'Selecione o tipo de transmissão.',
        message: 'A mensagem não pode ser transmitida vazia.'
    };

    Object.keys(fields).forEach(function(key) {
        const field = fields[key];
        if (!field) return;
        field.addEventListener('invalid', function() {
            field.setCustomValidity(customMessages[key] || '');
        });
        field.addEventListener('input', function() {
            field.setCustomValidity('');
        });
        field.addEventListener('change', function() {
            field.setCustomValidity('');
        });
    });

    function setError(fieldName, message) {
        fields[fieldName].classList.add('input-error');
        fields[fieldName].setAttribute('aria-invalid', 'true');
        errors[fieldName].textContent = message;
    }

    function clearError(fieldName) {
        fields[fieldName].classList.remove('input-error');
        fields[fieldName].setAttribute('aria-invalid', 'false');
        errors[fieldName].textContent = '';
    }

    function isValidEmail(email) {
        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    }

    contactForm.addEventListener('submit', function(event) {
        event.preventDefault();

        let isValid = true;
        Object.keys(fields).forEach(clearError);
        feedback.textContent = '';
        feedback.className = 'form-feedback';

        if (fields.name.value.trim().length < 3) {
            setError('name', 'Informe um nome com pelo menos 3 caracteres.');
            isValid = false;
        }

        if (!isValidEmail(fields.email.value.trim())) {
            setError('email', 'Informe um e-mail válido.');
            isValid = false;
        }

        if (fields.subject.value === '') {
            setError('subject', 'Selecione um assunto.');
            isValid = false;
        }

        if (fields.message.value.trim().length < 20) {
            setError('message', 'Escreva uma mensagem com pelo menos 20 caracteres.');
            isValid = false;
        }

        if (!isValid) {
            feedback.textContent = 'Revise os campos destacados antes de enviar.';
            feedback.classList.add('form-feedback-error');
            return;
        }

        contactForm.reset();
        Object.keys(fields).forEach(clearError);
        feedback.innerHTML = 'Solicitação enviada com sucesso para o Canal da Missão AURA.<br><span>Protocolo de comunicação registrado.</span>';
        feedback.classList.add('form-feedback-success');
    });
});
