function showAuth(type) {

    const signupForm = document.getElementById('signupForm');
    const loginForm = document.getElementById('loginForm');

    const signupTab = document.getElementById('signupTab');
    const loginTab = document.getElementById('loginTab');

    if (!signupForm || !loginForm) {
        return;
    }

    if (type === 'signup') {

        signupForm.hidden = false;
        loginForm.hidden = true;

        signupTab.classList.add('active');
        loginTab.classList.remove('active');

    } else {

        signupForm.hidden = true;
        loginForm.hidden = false;

        loginTab.classList.add('active');
        signupTab.classList.remove('active');

    }
}