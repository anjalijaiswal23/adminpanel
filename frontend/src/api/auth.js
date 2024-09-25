import sendRequest from "./sendrequest";
import endpoints from "../Constants/endpoints";

export const AuthLogin = (body) => {
    const url = endpoints.loginApi();
    const headers = {
      'Content-Type': 'application/json',
    };
    return sendRequest({
      url,
      headers,
      method: "POST",
      body: body
    });
  };

  export const SetPasswordApi = (body, token) => {
    const url = endpoints.setpassword();
    const headers = {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}` 
    };
    
    return sendRequest({
      url,
      headers,
      method: "POST",
      body: JSON.stringify(body) 
    });
  };

  export const InviteUserApi = (body, token) => {
    const url = endpoints.InviteUser();  // Ensure this returns a valid URL
    const headers = {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
    };
    
    return sendRequest({
      url,
      headers,
      method: "POST",
      body: JSON.stringify(body),  // Convert body to JSON string
    });
  };
  
  