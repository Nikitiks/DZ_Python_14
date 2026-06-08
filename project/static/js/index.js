

// document.addEventListener('DOMContentLoaded', function() {
//     var elems = document.querySelectorAll('.datepicker');
//     var options = document.querySelectorAll('options');
//     var instances = M.Datepicker.init(elems, options);
// });


document.addEventListener('DOMContentLoaded', function() {
    M.Datepicker.init(document.querySelectorAll('.datepicker'), {
        format: 'yyyy-mm-dd',  // формат даты
        autoClose: true
    });

    M.FormSelect.init(document.querySelectorAll('select'));
});