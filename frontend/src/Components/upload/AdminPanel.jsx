import React, { useState } from 'react';
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome';
import { faUpload,faBars } from '@fortawesome/free-solid-svg-icons'; // or '@fortawesome/free-regular-svg-icons' if you need a regular icon

import PDFUploader from './PDFUploader';

const AdminPanel = () => {
  const [drawerPos, setDrawerPos] = useState(1);
  const [selectedComponent, setSelectedComponent] = useState("upload");

  const handleDrawer = () => {
    setDrawerPos((prevPos) => (prevPos < 2 ? prevPos + 1 : 0));
  };

  const handleComponentChange = (component) => {
    setSelectedComponent(component); 
  };

  let drawerClass = [];
  let mainClass = [];
  if (drawerPos === 1) {
    drawerClass.push("drawerMin");
    mainClass.push("mainMin");
  } else if (drawerPos === 2) {
    drawerClass.push("drawerOpen");
    mainClass.push("mainOpen");
  }

  const renderContent = () => {
    switch (selectedComponent) {
      case 'admin':
        return <>Admin Content Here</>;
      case 'upload':
        return <><PDFUploader/></>;
      case 'teamInvite':
        return <p>Team Invite Content Here</p>;
      case 'delete':
        return <p>Delete Content Here</p>;
      default:
        return <p>tloremque hic.</p>; // Default content
    }
  };

  return (
    <div className="App">
      <navbar>
        <i className="material-icons" onClick={handleDrawer}><FontAwesomeIcon icon={faBars} /></i>
      </navbar>
      <aside className={drawerClass.join(" ")}>
        <ul>
          <li onClick={() => handleComponentChange('upload')}><div className='icon'><FontAwesomeIcon icon={faUpload} /></div><span>Upload</span></li>
          <li onClick={() => handleComponentChange('admin')}><div className='icon'><FontAwesomeIcon icon={faUpload} /></div><span>Admin</span></li>
          <li onClick={() => handleComponentChange('teamInvite')}><div className='icon'><FontAwesomeIcon icon={faUpload} /></div><span>Team Invite</span></li>
          <li onClick={() => handleComponentChange('delete')}><div className='icon'><FontAwesomeIcon icon={faUpload} /></div><span>Delete</span></li>
        </ul>
      </aside>
      <main className={mainClass.join(" ")}>
        {renderContent()} 
      </main>
    </div>
  );
};

export default AdminPanel;
