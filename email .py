function myFunction() {
  var folder = DriveApp.getFolderById("1dcTCi_OGl411NcfrDrU3Jr9KxHAO4Jf7");

  var threads = GmailApp.search("has:attachment is:unread");

  threads.forEach(function(thread) {

    var messages = thread.getMessages();

    messages.forEach(function(message) {

      var attachments = message.getAttachments();

      attachments.forEach(function(file) {
        folder.createFile(file);
      });

      message.markRead();

    });

  });
}
