import './App.scss';
import 'bootstrap/dist/css/bootstrap.min.css';
import { BrowserRouter as Router, Routes, Route, Navigate,createBrowserRouter ,RouterProvider} from 'react-router-dom';
import { useEffect, useState } from 'react';
import LoginPage from './Components/Authorization/LoginPage';
import PDFUploader from './Components/upload/PDFUploader';
import PDFEditor from './Components/FileViewer/Fileview';
import { ToastContainer } from 'react-toastify';
import RequireAuth from './Components/Authorization/RequireAuth';
import { checkAuth } from './Components/Utils/Auth';
import SetPassword from './Components/Authorization/SetPassword';

import Home from './Pages/Home';
import Layout from './Layout/Layout';
import Pagenotfound from './Components/Shared/Pagenotfound';
import TeamApp from './Components/Myteam/Team';

const router = createBrowserRouter([
  {
    path: "/login",
    element: <LoginPage />,
  },
  {
    path: "/set_password",
    element: <SetPassword />,
  },
  {
    path: "/edit-pdf",
    element:   <PDFEditor />,
  },
  {
    path: "/",
    element: <Layout/>,
    children: [
      {
        path: "/",
        element: <Home />,
      },
      {
        path: "*",
        element: <Pagenotfound />,
      },
      {
        path: "/upload",
        element: <PDFUploader />,
      },
      {
        path: "/team",
        element: <TeamApp/>,
      },
    ],
  },

]);

function App() {
  return (
    <div className="App">
       <ToastContainer />
      <RouterProvider router={router} />
    </div>
  );
}

export default App;
