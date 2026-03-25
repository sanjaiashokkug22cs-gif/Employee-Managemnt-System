// API Base URL
const API_URL = 'http://127.0.0.1:5000/api';

// Authentication Manager
const Auth = {
    login: async (email, password) => {
        try {
            const response = await fetch(`${API_URL}/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email, password })
            });
            if (response.ok) {
                const user = await response.json();
                localStorage.setItem('currentUser', JSON.stringify(user));
                return user;
            }
            return null;
        } catch (error) {
            console.error('Login error:', error);
            return null;
        }
    },
    logout: () => {
        localStorage.removeItem('currentUser');
        window.location.href = 'index.html';
    },
    getCurrentUser: () => {
        return JSON.parse(localStorage.getItem('currentUser'));
    },
    logAttendance: async (seconds) => {
        const user = Auth.getCurrentUser();
        const h = Math.floor(seconds / 3600);
        const m = Math.floor((seconds % 3600) / 60);
        const s = (seconds % 60);
        
        const newLog = {
            userId: user.id,
            userName: user.name,
            role: user.position,
            date: new Date().toLocaleDateString(),
            workTime: `${h}h ${m}m ${s}s`
        };

        try {
            await fetch(`${API_URL}/attendance`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(newLog)
            });
        } catch (error) {
            console.error('Attendance log error:', error);
        }
    },
    submitLeave: async (requestData) => {
        const user = Auth.getCurrentUser();
        const newRequest = {
            userId: user.id,
            userName: user.name,
            userEmail: user.email,
            ...requestData
        };
        try {
            const response = await fetch(`${API_URL}/leaves`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(newRequest)
            });
            return response.ok;
        } catch (error) {
            console.error('Leave submission error:', error);
            return false;
        }
    },
    assignProject: async (assignmentData) => {
        try {
            const response = await fetch(`${API_URL}/projects`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(assignmentData)
            });
            return response.ok;
        } catch (error) {
            console.error('Project assignment error:', error);
            return false;
        }
    },
    sendPayroll: async (payrollData) => {
        try {
            const response = await fetch(`${API_URL}/payroll`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payrollData)
            });
            return response.ok;
        } catch (error) {
            console.error('Payroll error:', error);
            return false;
        }
    },
    // Helper methods for fetching data
    getEmployees: async () => {
        const response = await fetch(`${API_URL}/employees`);
        return await response.json();
    },
    getAttendanceLogs: async () => {
        const response = await fetch(`${API_URL}/attendance`);
        return await response.json();
    },
    getLeaveRequests: async () => {
        const response = await fetch(`${API_URL}/leaves`);
        return await response.json();
    },
    getProjectAssignments: async () => {
        const response = await fetch(`${API_URL}/projects`);
        return await response.json();
    },
    getPayrollLogs: async () => {
        const response = await fetch(`${API_URL}/payroll`);
        return await response.json();
    },
    updateLeaveStatus: async (id, status) => {
        const response = await fetch(`${API_URL}/leaves/${id}`, {
            method: 'PATCH',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ status })
        });
        return response.ok;
    }
};

// Form Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    const unifiedForm = document.getElementById('unified-login');

    if (unifiedForm) {
        unifiedForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const email = document.getElementById('login-email').value;
            const password = document.getElementById('login-password').value;
            
            const user = await Auth.login(email, password);

            if (user) {
                if (user.role === 'admin') {
                    window.location.href = 'admin.html';
                } else {
                    window.location.href = 'user.html';
                }
            } else {
                alert('Invalid Credentials');
            }
        });
    }
});
