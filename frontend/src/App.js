import './App.scss';
import 'bootstrap/dist/css/bootstrap.min.css';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { useEffect, useState } from 'react';
import LoginPage from './Components/Authorization/LoginPage';
import PDFUploader from './Components/upload/PDFUploader';
import PDFEditor from './Components/FileViewer/Fileview';
import { ToastContainer } from 'react-toastify';
import RequireAuth from './Components/Authorization/RequireAuth';
import { checkAuth } from './Components/Utils/Auth';
import SetPassword from './Components/Authorization/SetPassword';
import AdminPanel from './Components/upload/AdminPanel';

const App = () => {
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  useEffect(() => {
    const verifyAuth = async () => {
      const loggedIn = await checkAuth();
      setIsAuthenticated(loggedIn);
    };

    verifyAuth();
  }, []);

  return (
    <Router>
      <div className="App">
        <ToastContainer />
        <Routes>
          <Route path="/" element={isAuthenticated ? <Navigate to="/upload" /> : <LoginPage />} />

          <Route
            path="/upload"
            element={
              <RequireAuth>
                <AdminPanel/>
                {/* <PDFUploader /> */}
              </RequireAuth>
            }
          />
                    <Route
            path="/set_password"
            element={
              <RequireAuth>
               <SetPassword/>
              </RequireAuth>
            }
          />
          <Route
            path="/edit-pdf"
            element={
              <RequireAuth>
                <PDFEditor />
              </RequireAuth>
            }
          />
        </Routes>
      </div>
    </Router>
  );
};

export default App;
