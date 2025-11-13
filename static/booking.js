// Booking calendar functionality
document.addEventListener('DOMContentLoaded', function() {
    const checkInInput = document.getElementById('check-in');
    const checkOutInput = document.getElementById('check-out');
    const nightsCount = document.querySelector('.nights-count');
    const totalPrice = document.querySelector('.total-price');
    const bookButton = document.querySelector('.book-button');
    const bookingForm = document.getElementById('booking-form');

    // Get property price from the page
    const priceElement = document.querySelector('.property-price');
    const priceText = priceElement ? priceElement.textContent : '£0';
    const pricePerNight = parseInt(priceText.replace(/[£,]/g, '').split(' ')[0]);

    // Set minimum date to today
    const today = new Date().toISOString().split('T')[0];
    checkInInput.setAttribute('min', today);
    checkOutInput.setAttribute('min', today);

    // Calculate nights and total price
    function calculateBooking() {
        const checkIn = checkInInput.value;
        const checkOut = checkOutInput.value;

        if (checkIn && checkOut) {
            const checkInDate = new Date(checkIn);
            const checkOutDate = new Date(checkOut);

            // Validate dates
            if (checkOutDate <= checkInDate) {
                nightsCount.textContent = 'Check-out must be after check-in';
                totalPrice.textContent = '';
                bookButton.disabled = true;
                // Clear hidden fields
                document.getElementById('num_nights').value = '';
                document.getElementById('total_price').value = '';
                return;
            }

            // Calculate number of nights
            const timeDiff = checkOutDate - checkInDate;
            const nights = Math.ceil(timeDiff / (1000 * 60 * 60 * 24));

            // Calculate total
            const total = nights * pricePerNight;

            // Update UI
            nightsCount.textContent = `${nights} night${nights > 1 ? 's' : ''}`;
            totalPrice.textContent = `Total: £${total.toLocaleString()}`;
            bookButton.disabled = false;
            
            // Store values in hidden fields for form submission
            document.getElementById('num_nights').value = nights;
            document.getElementById('total_price').value = total;
        } else {
            nightsCount.textContent = 'Select dates to see total';
            totalPrice.textContent = '';
            bookButton.disabled = true;
            // Clear hidden fields
            document.getElementById('num_nights').value = '';
            document.getElementById('total_price').value = '';
        }
    }

    // Update check-out minimum date when check-in changes
    checkInInput.addEventListener('change', function() {
        const checkInDate = new Date(this.value);
        const nextDay = new Date(checkInDate);
        nextDay.setDate(nextDay.getDate() + 1);
        checkOutInput.setAttribute('min', nextDay.toISOString().split('T')[0]);
        calculateBooking();
    });

    checkOutInput.addEventListener('change', calculateBooking);

    // Handle form submission
    bookingForm.addEventListener('submit', function(e) {
        e.preventDefault();

        const checkIn = checkInInput.value;
        const checkOut = checkOutInput.value;

        if (!checkIn || !checkOut) {
            alert('Please select both check-in and check-out dates');
            return;
        }

        // Convert dates to datetime objects (ISO format)
        const checkInDate = new Date(checkIn);
        const checkOutDate = new Date(checkOut);

        // Validate dates
        if (checkOutDate <= checkInDate) {
            alert('Check-out date must be after check-in date');
            return;
        }

        // Submit the form
        this.submit();
    });
});
