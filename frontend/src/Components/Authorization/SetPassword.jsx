import React from 'react';
import { SetPasswordApi } from '../../api/auth';

function SetPassword() {
  const [state, setState] = React.useState({
    password: "",
    cPassword: ""
  });

  const [passMatch, setPassMatch] = React.useState(true);
  const [errorMessage, setErrorMessage] = React.useState(null);

  React.useEffect(() => {
    validatePassword();
  }, [state]);

  const handleChange = (e) => {
    const { id, value } = e.target;
    setState((prevState) => ({
      ...prevState,
      [id]: value
    }));
  };

  const validatePassword = () => {
    setPassMatch(state.password === state.cPassword);
  };

  const createAccount = async () => {
    validatePassword();

    if (!passMatch || !state.password) {
      setErrorMessage("Passwords do not match or password is empty");
      return;
    }

    try {
      const body = {
        password: state.password,
      };
      
      const token = localStorage.getItem('token');

      const response = await SetPasswordApi(body, token);

      if (response.status === 200) {
        alert("Password updated successfully");
      } else {
        setErrorMessage("Failed to update password");
      }
    } catch (error) {
      console.error("Error updating password:", error);
      setErrorMessage("An error occurred");
    }
  };

  return (
    <div className="login-page">
      <div className="form">
        <input
          aria-label="Password"
          type="password"
          className="form-control"
          id="password"
          placeholder="Password"
          value={state.password}
          onChange={handleChange}
          aria-required="true"
        />

        <input
          aria-label="Confirm Password"
          type="password"
          className={`form-control ${passMatch ? "" : "input-error-border"}`}
          id="cPassword"
          placeholder="Confirm Password"
          value={state.cPassword}
          onChange={handleChange}
          aria-required="true"
          aria-invalid={!passMatch}
        />

        <div className="input-error">
          {passMatch ? "" : "Error: Passwords do not match"}
        </div>

        {errorMessage && <div className="input-error">{errorMessage}</div>}

        <button aria-label="Create Account" onClick={createAccount}>
          Update
        </button>
      </div>
    </div>
  );
}

export default SetPassword;
