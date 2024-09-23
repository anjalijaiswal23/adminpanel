import './App.scss';
import 'bootstrap/dist/css/bootstrap.min.css';
import { BrowserRouter as Router, Routes, Route} from 'react-router-dom';
import LoginPage from './Components/Authorization/LoginPage';
import PDFUploader from './Components/upload/PDFUploader';
import PDFEditor from './Components/FileViewer/Fileview';
import { ToastContainer } from "react-toastify";

function App() {
  return (
    <Router>
      <div className="App">
      <ToastContainer/> 
        <Routes>
          <Route path="/" element={<LoginPage />} />
          <Route path="/upload" element={<PDFUploader />} />
          <Route path="/edit-pdf" element={<PDFEditor />} />
        </Routes>
      </div>
    </Router>
  );
}
export default App;
