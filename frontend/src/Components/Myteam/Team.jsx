import React from 'react';
import Table from './Table';

const TeamApp = () => {
  const headers = ['User Name', 'Email', 'Doc uploaded'];
  const data = [
    { userName: 'UserName-1', email: 'user@gmail.com', docUploaded: 'test.pfd' },
    // Add more rows as needed
  ];

  return (
    <div className="App">
      <Table headers={headers} data={data} />
    </div>
  );
};

export default TeamApp;