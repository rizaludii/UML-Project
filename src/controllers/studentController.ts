class StudentController {
    constructor(private studentRepo: any) {}

    async getAllStudents(req: any, res: any) {
        try {
            const students = await this.studentRepo.findAll();
            res.status(200).json(students);
        } catch (error) {
            res.status(500).json({ message: 'Error retrieving students' });
        }
    }

    async getStudentById(req: any, res: any) {
        const { id } = req.params;
        try {
            const student = await this.studentRepo.findById(id);
            if (student) {
                res.status(200).json(student);
            } else {
                res.status(404).json({ message: 'Student not found' });
            }
        } catch (error) {
            res.status(500).json({ message: 'Error retrieving student' });
        }
    }

    async createStudent(req: any, res: any) {
        const newStudent = req.body;
        try {
            const createdStudent = await this.studentRepo.save(newStudent);
            res.status(201).json(createdStudent);
        } catch (error) {
            res.status(500).json({ message: 'Error creating student' });
        }
    }

    async updateStudent(req: any, res: any) {
        const { id } = req.params;
        const updatedData = req.body;
        try {
            const updatedStudent = await this.studentRepo.update(id, updatedData);
            if (updatedStudent) {
                res.status(200).json(updatedStudent);
            } else {
                res.status(404).json({ message: 'Student not found' });
            }
        } catch (error) {
            res.status(500).json({ message: 'Error updating student' });
        }
    }
}

export default StudentController;