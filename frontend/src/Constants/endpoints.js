const baseUrl = window.location.origin;
const apiUrl = `${baseUrl}/backend/api/v1`;

// Endpoints for all the REST APIs
const endpoints = {
  loginApi:()=> `${apiUrl}/login`,
  setpassword:()=> `${apiUrl}/set_password`
};

export default endpoints;

