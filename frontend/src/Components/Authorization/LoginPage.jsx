import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import heroImg from "../../assets/hero.png";
import { AuthLogin } from '../../api/auth';
import { ToastManager } from '../CommonToaster/Toastify';

const LoginPage = () => {
  const navigate = useNavigate();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');

  const onLoginClick = async (event) => {
    event.preventDefault();
  
    try {
      const payload = {
        email: email,
        password: password,
      };

      const response = await AuthLogin(payload);
      if (response.status === 200) {
      localStorage.setItem('token', response.data.token);
      localStorage.setItem('user', JSON.stringify({
        uuid: response.data.uuid,
        email: response.data.email,
        role: response.data.role,
      }));

        ToastManager.success(response.message);
        navigate('/upload');
      } else {
        ToastManager.error(response.message);
      }
    } catch (error) {
      console.error(error);
      ToastManager.error('An error occurred. Please try again later.');
    }
  };
  

  return (
    <div className="container-fluid vh-100">
      <div className="row h-100">
        <div className="col-md-6 bg-purple d-flex align-items-center justify-content-center">
          <img
            src={heroImg}
            alt="Login illustration"
            className="img-fluid max-width-400 w-50"
          />
        </div>
        <div className="col-md-6 d-flex align-items-center justify-content-center">
          <div className="p-4 w-75">
            <p className="card-title text-center mb-4">Login into Your Account</p>
            <form>
              <div className="mb-3">
                <label htmlFor="email" className="form-label">Email ID</label>
                <input
                  type="email"
                  className="form-control form-control-lg"
                  id="email"
                  placeholder="Email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                />
              </div>
              <div className="mb-3">
                <label htmlFor="password" className="form-label">Password</label>
                <input
                  type="password"
                  className="form-control form-control-lg"
                  id="password"
                  placeholder="Password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                />
              </div>
              <div className="d-flex justify-content-between align-items-center mb-3">
                <div className="form-check">
                  <input
                    type="checkbox"
                    className="form-check-input"
                    id="remember"
                  />
                  <label className="form-check-label" htmlFor="remember">
                    Keep Me Signed In
                  </label>
                </div>
                <label className="form-check-label" href="#">Forgot Password?</label>
              </div>
              <button type="submit" onClick={onLoginClick} className="btn btn-primary mt-4 w-100">LOGIN</button>
            </form>
          </div>
        </div>
      </div>
    </div>
  );
};

export default LoginPage;
