# NOTES.md

## Étape 1 — Constat des failles de la classe Equipement

Après avoir testé la classe `Equipement` de la séance 2, plusieurs failles ont été constatées.

### 1. Problème de validation
La classe accepte des états incorrects comme `xyz`, car aucune vérification n'est effectuée lors de la création ou de la modification d'un équipement.

### 2. Problème d'encapsulation
L'identifiant peut être modifié directement après la création d'un équipement, ce qui peut entraîner des incohérences dans le parc.

### 3. Absence de contrôle des identifiants
La classe accepte des identifiants invalides comme `???`, car aucune règle de validation n'est définie.

### 4. Problème de comparaison
Deux équipements possédant le même identifiant ne sont pas automatiquement considérés comme égaux, car la méthode spéciale `__eq__` n'est pas définie.

### 5. Absence de tri
La fonction `sorted()` ne peut pas trier directement une liste d'équipements, car la méthode spéciale `__lt__` n'est pas définie.

## Conclusion

Ces différentes failles montrent que la classe de la séance 2 manque de contrôles et de mécanismes de protection. La séance 3 permettra de corriger ces problèmes en utilisant les propriétés, les méthodes spéciales et les méthodes de validation.