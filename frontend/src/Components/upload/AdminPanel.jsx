import React, { useState } from 'react';
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome';
import { faUpload, faBars } from '@fortawesome/free-solid-svg-icons'; 
import PDFUploader from './PDFUploader';
import { SidebarData } from '../Sidebar/SidebarData';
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
        return <p>Default Content Here</p>;
    }
  };

  const sidebarData = SidebarData(); // Fetching the sidebar data

  return (
    <div className="App">
      <navbar>
        <i className="material-icons" onClick={handleDrawer}>
          <FontAwesomeIcon icon={faBars} />
        </i>
      </navbar>
      <aside className={drawerClass.join(" ")}>
        <ul>
          {sidebarData.map((item, index) => (
            <li key={index}>
              <div onClick={() => handleComponentChange(item.path)} className="menuItem">
                <div className="icon">
                  <img src={item.icon} alt={`${item.name} icon`} />
                </div>
                <span>{item.name}</span>
              </div>
              {item.subMenu && (
                <ul className="subMenu">
                  {item.subMenu.map((subItem, subIndex) => (
                    <li key={subIndex} onClick={() => handleComponentChange(subItem.path)}>
                      <span>{subItem.name}</span>
                    </li>
                  ))}
                </ul>
              )}
            </li>
          ))}
        </ul>
      </aside>
      <main className={mainClass.join(" ")}>
        {renderContent()}
      </main>
    </div>
  );
};

export default AdminPanel;
