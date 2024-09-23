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