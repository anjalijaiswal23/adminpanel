import React, { useState } from 'react';
import Table from '../Shared/CommonTable';
import InviteModal from './InviteModal';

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

            <Table headers={headers} data={data} />
            <InviteModal
        show={modalShow}
        onHide={() => setModalShow(false)}
        onInvite={handleInvite}
      />
        </div>
    );
};

export default TeamApp;