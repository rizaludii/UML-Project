export class StudentRepo {
    private students: Array<{ id: number; name: string; age: number; email: string }> = [];

    findAll() {
        return this.students;
    }

    findById(id: number) {
        return this.students.find(student => student.id === id);
    }

    save(student: { id: number; name: string; age: number; email: string }) {
        this.students.push(student);
    }

    update(id: number, updatedStudent: { name?: string; age?: number; email?: string }) {
        const student = this.findById(id);
        if (student) {
            Object.assign(student, updatedStudent);
        }
    }
}