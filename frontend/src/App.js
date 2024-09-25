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
import AdminPanel from './Components/upload/AdminPanel';
import Sidebar from './Components/Sidebar/Sidebar';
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
      <RouterProvider router={router} />
    </div>
  );
}
// const App = () => {
//   const [isAuthenticated, setIsAuthenticated] = useState(false);

//   useEffect(() => {
//     const verifyAuth = async () => {
//       const loggedIn = await checkAuth();
//       setIsAuthenticated(loggedIn);
//     };

//     verifyAuth();
//   }, []);

//   return (
//     <Router>
//       <div className="App">
//         <ToastContainer />
//         <Sidebar />
//         <Routes>
//           <Route path="/" element={isAuthenticated ? <Navigate to="/upload" /> : <LoginPage />} />

//           <Route
//             path="/upload"
//             element={
//               <RequireAuth>
//                 {/* <Sidebar/> */}
//                 <PDFUploader />
//               </RequireAuth>
//             }
//           />
//           <Route
//             path="/set_password"
//             element={
//               <RequireAuth>
//                 <SetPassword />
//               </RequireAuth>
//             }
//           />
//           <Route
//             path="/edit-pdf"
//             element={
//               <RequireAuth>
//                 <PDFEditor />
//               </RequireAuth>
//             }
//           />
//         </Routes>
//       </div>
//     </Router>
//   );
// };

export default App;
