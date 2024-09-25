// import { Upload } from 'lucide-react';
// import { useNavigate } from 'react-router-dom';
// import { useState } from 'react';

// const PDFUploader = () => {
//   const [fileName, setFileName] = useState(null);
//   const navigate = useNavigate();

//   const handleFileChange = (event) => {
//     const uploadedFile = event.target.files[0];
//     if (uploadedFile && uploadedFile.type === 'application/pdf') {
//       setFileName(uploadedFile.name);
//       navigate('/edit-pdf');
//     } else {
//       alert('Please upload a valid PDF file');
//     }
//   };

//   return (
//     <div className="uploader-container">
//       <h2 className="heading">
//         Upload your file to edit and modify <span>here</span>
//       </h2>

//       {fileName && <p className="file-name">File: {fileName}</p>}

//       <input
//         type="file"
//         accept="application/pdf"
//         onChange={handleFileChange}
//         style={{ display: 'none' }}
//         id="pdf-upload"
//       />

//       <label htmlFor="pdf-upload" className="upload-btn">
//         Upload <Upload className="upload-icon" size={20} />
//       </label>

//       <p className="hint">or drop PDF here</p>
//     </div>
//   );
// };

// export default PDFUploader;


import React from 'react';
import CommonTable from '../Shared/CommonTable';
import UploadModal from './UploadModal';
import { useState } from 'react';

const TeamApp = () => {
  const headers = ['User Name', 'Email', 'Doc uploaded'];
  const data = [
    { userName: 'UserName-1', email: 'user@gmail.com', docUploaded: 'test.pfd' },
  ];
  const [modalShow, setModalShow] = useState(false);
  const handleInvite = () => {
    console.log("Invite sent!");
    setModalShow(false);
  };

  return (
    <div className="App">
      <div className='header-wrap'>
        <div className="left-wrap">
          <h2>My Team</h2>
        </div>
        <div className="right-wrap">
          <button className="invite-button" onClick={() => setModalShow(true)}>
            + Invite
          </button>
        </div>
      </div>

      <CommonTable headers={headers} data={data} />
      <UploadModal
        show={modalShow}
        onHide={() => setModalShow(false)}
        onInvite={handleInvite}
      />
    </div>
  );
};

export default TeamApp;