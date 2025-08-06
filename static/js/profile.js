const profileBtn = document.getElementById('profileBtn');
const profileMenu = document.getElementById('profileMenu');
let fl = 0;

// Toggle profile dropdown menu
profileBtn.addEventListener('click', () => {
  profileMenu.classList.remove('hidden');
  if (fl === 0) {
    fl = 1;
  } else {
    profileMenu.classList.add('hidden');
    fl = 0;
  }
});

// Close profile menu when clicking outside
document.addEventListener('click', function (e) {
  if (!profileBtn.contains(e.target) && !profileMenu.contains(e.target)) {
    profileMenu.classList.add('hidden');
    fl = 0; // Reset flag
  }
});

// Preview profile image in main form
function loadPreview(event) {
  const output = document.getElementById('profile-preview');
  const file = event.target.files[0];

  if (file && file.type.startsWith('image/')) {
    output.src = URL.createObjectURL(file);
  }
}

// Open modal by ID
function openModal(id) {
  document.getElementById(id).classList.remove('hidden');
}

// Close modal by ID
function closeModal(id) {
  document.getElementById(id).classList.add('hidden');
}

// Preview profile image in modal
function modalLoadPreview(event) {
  const output = document.getElementById('modal-profile-preview');
  const file = event.target.files[0];

  if (file && file.type.startsWith('image/')) {
    output.src = URL.createObjectURL(file);
  }
}





 
