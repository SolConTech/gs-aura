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

    function setError(fieldName, message) {
        fields[fieldName].classList.add('input-error');
        errors[fieldName].textContent = message;
    }

    function clearError(fieldName) {
        fields[fieldName].classList.remove('input-error');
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

        if (fields.message.value.trim().length < 10) {
            setError('message', 'Escreva uma mensagem com pelo menos 10 caracteres.');
            isValid = false;
        }

        if (!isValid) {
            feedback.textContent = 'Revise os campos destacados antes de enviar.';
            feedback.classList.add('form-feedback-error');
            return;
        }

        contactForm.reset();
        feedback.textContent = 'Mensagem validada com sucesso. Obrigado pelo contato!';
        feedback.classList.add('form-feedback-success');
    });
});
