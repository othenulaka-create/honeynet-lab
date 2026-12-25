#!/bin/bash
# nightly finance DB backup 
mysqldump -u db_admin -p'Fin@nce2025' finance > /var/backups/finance.sql 
