const baseUrl = "https://r7fqkxkf-5050.inc1.devtunnels.ms"
const apiUrl = `${baseUrl}/backend/api/v1`;

// Endpoints for all the REST APIs
const endpoints = {
  loginApi:()=> `${apiUrl}/login`,
  setpassword:()=> `${apiUrl}/set_password`,
  InviteUser:()=> `https://r7fqkxkf-5050.inc1.devtunnels.ms/backend/api/v1/invite_user`
};

export default endpoints;

