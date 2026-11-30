CREATE USER 'ap_n2_c2_api'@'localhost' IDENTIFIED BY 'apn2c2api';

GRANT ALL PRIVILEGES ON ap_n2_c2_api.* TO 'ap_n2_c2_api'@'localhost';

FLUSH PRIVILEGES;